import sqlite3

from pathlib import Path
from typing import Optional

from mesh_console.config import Config


# The oldest schema this code can read, not the newest it has seen.
#
# mesh-collector owns the schema and writes the version into meta; the two
# projects upgrade independently, so a reader has to say out loud what it needs.
# The rule the version number follows is documented in mesh-collector's
# schema.sql, which is the authority: a MAJOR bump breaks readers, a MINOR bump
# only adds. So the check below accepts any archive with the same major and a
# version at least this high, and this constant moves only when a query here
# starts depending on something newer.
#
# This is 0.10.0 for a concrete reason: `_MESSAGE_COLUMNS` in queries.py selects
# `emoji`, which 0.10.0 added, so 0.10.0 is the oldest archive this code can open.
# It was 0.8.0 before that for the six telemetry columns in `_NODE_COLUMNS`,
# 0.7.0 before that for direct_messages.to_node, and 0.6.0 before that. Each move
# up is the same trade taken knowingly: the reader gains what the new column
# shows and loses the ability to read the archives written before it.
#
# RxOnly moved to 0.10.0 in the same session and for the same reason. That the two
# readers happen to agree right now is not the arrangement changing — the constants
# are still separate, still deliberately not imported from one another, and the next
# column either of them selects alone will part them again.
#
# The trade is cheaper than it was. Until 0.10.0 the collector met a version bump
# by rebuilding, so raising this floor meant a reader that could not open the
# archive it had until the archive was thrown away and rebuilt; the collector now
# upgrades an additive bump in place and keeps its rows. What the floor still
# costs is order — the collector has to run first, because this refuses an archive
# it has not migrated yet.
REQUIRED_SCHEMA = "0.10.0"




class SchemaVersionMismatch(RuntimeError):
  """Raised when the archive's schema isn't one this code can read."""




def _parse_version(version: str) -> Optional[tuple[int, int, int]]:
  """Split 'MAJOR.MINOR.PATCH' into comparable parts, or None if it isn't one."""
  parts = version.strip().split(".")
  if len(parts) != 3:
    return None
  try:
    return (int(parts[0]), int(parts[1]), int(parts[2]))
  except ValueError:
    return None




def is_compatible(archive_version: str, required: str = REQUIRED_SCHEMA) -> bool:
  """Whether an archive at `archive_version` is readable by code needing `required`.

  Same major, and no older than what is required. An unparseable version is not
  compatible with anything: a reader that cannot tell what it is looking at
  should not proceed to select columns from it.
  """
  found = _parse_version(archive_version)
  needed = _parse_version(required)

  if found is None or needed is None:
    return False

  return found[0] == needed[0] and found >= needed




class ArchiveUnavailable(RuntimeError):
  """Raised when the archive cannot be opened at all."""




class ArchiveNotConfigured(ArchiveUnavailable):
  """Raised when DB_PATH has not been set to anything.

  Separate from the archive being unreachable, because the fix is different: one
  means "tell me where it is", the other means "it isn't there".
  """




def archive_path() -> Optional[Path]:
  """The configured archive as an absolute path, or None when DB_PATH is unset.

  `~` is expanded here because SQLite will not do it — a `DB_PATH` of
  `~/mesh-collector/data/db.sqlite` would otherwise be looked for in a directory
  literally named `~`. Relative paths resolve against the working directory once,
  at startup, so a later `chdir` cannot move the archive, and so every error
  message below can name the absolute path that was actually tried.
  """
  raw = (Config.get("DB_PATH") or "").strip()
  if not raw:
    return None
  return Path(raw).expanduser().resolve()




# How long a read waits for a lock before giving up, in milliseconds.
#
# This was 2500, which is sqlite3's own order of magnitude and the wrong one for
# this program. Every read here runs on Textual's event loop, so a busy timeout is
# not a delay before an error — it is the number of milliseconds the interface can
# be frozen for, with no keystroke processed and no frame painted, by a lock this
# reader has no part in. Two and a half seconds of that is indistinguishable from a
# hang.
#
# What it buys back is small, because WAL is what actually keeps this reader out of
# the writer's way: readers do not block on the collector writing, and the cases
# that can still return SQLITE_BUSY — a checkpoint restart, a WAL index being
# recovered — are brief. And a read that gives up is not a failure anybody sees:
# `MeshConsoleApp.read` drops the connection, the next poll reopens it, and what was
# lost is one interval of a poll that runs every ten seconds. A quarter of a second
# is long enough to ride out a checkpoint and short enough to feel like a stutter
# rather than a stall, and losing a poll is cheaper than either.
#
# One knob written in two places, because sqlite3 sets a busy timeout from
# `connect(timeout=)` in seconds and the PRAGMA below then overrides it in
# milliseconds. They must not be allowed to disagree.
BUSY_TIMEOUT_MS = 250




def get_db_connection() -> sqlite3.Connection:
  """Open the archive read-only.

  mesh-collector is the only writer. query_only makes that structural rather
  than a convention: a stray INSERT in this project fails at the connection
  rather than reaching the archive.
  """
  path = archive_path()
  if path is None:
    raise ArchiveNotConfigured(
      "DB_PATH is not set, so there is no archive to read. Point it at the "
      "database mesh-collector writes — see config-sample.json, or export "
      "MESH_CONSOLE_DB_PATH."
    )

  # Built through as_uri() rather than by interpolation: a path containing '?'
  # or '#' would otherwise be parsed as a URI query or fragment and the open
  # would fail on a filename that is perfectly legal on disk.
  uri = f"{path.as_uri()}?mode=ro"

  conn = sqlite3.connect(
    uri,
    uri=True,
    timeout=BUSY_TIMEOUT_MS / 1000,
  )

  conn.row_factory = sqlite3.Row
  conn.execute("PRAGMA query_only = ON;")
  conn.execute(f"PRAGMA busy_timeout = {BUSY_TIMEOUT_MS};")

  return conn




def data_version(conn: sqlite3.Connection) -> int:
  """A number that moves when somebody else has committed to the archive.

  This is what the poll asks before it asks anything else. Reading whether there
  is anything new to draw used to mean eleven statements and a full redraw of the
  sidebar, the device bar and whatever pane was open; this answers the same
  question in one statement in about three microseconds, and on a mesh that is
  quiet for most ten-second windows that is nearly always the whole of the answer.

  **It moves for other connections and not for this one, which is exactly the
  guarantee wanted here.** SQLite deliberately leaves the counter alone for
  changes made through the connection doing the asking, so on a read-write handle
  this is a trap: your own writes are invisible to it. `get_db_connection` opens
  `mode=ro` with `query_only` set, so this process cannot commit at all and
  mesh-collector is the only thing in the world that can move this number. The
  property that makes the PRAGMA dangerous elsewhere is the property that makes it
  correct here.

  **A value is only ever comparable with one taken from the same connection.** It
  is not a version of the file and SQLite promises nothing about what it starts at
  — two handles open on the same archive routinely disagree — so anything
  remembering one has to forget it when the connection goes, which is what
  `MeshConsoleApp.drop_connection` does.

  Each call is its own read transaction, which is what re-checks the WAL and is
  therefore what makes the answer current; a caller holding a transaction open
  would go on being told the version it started with, correctly and uselessly.
  """
  return conn.execute("PRAGMA data_version").fetchone()[0]




def get_meta(conn: sqlite3.Connection, key: str) -> Optional[str]:
  """Read a single meta value, or None if the collector hasn't published it."""
  row = conn.execute("SELECT value FROM meta WHERE key = ?", (key,)).fetchone()
  return row["value"] if row else None




def get_meta_int(conn: sqlite3.Connection, key: str, fallback: int) -> int:
  """Read an integer meta value, falling back when it is absent or unparseable.

  The fallback is deliberately conservative: an unpublished limit means we don't
  know what the collector keeps, not that we may assume a generous one.
  """
  value = get_meta(conn, key)
  if value is None:
    return fallback
  try:
    return int(value)
  except ValueError:
    return fallback




def get_meta_bool(conn: sqlite3.Connection, key: str, fallback: bool = False) -> bool:
  """Read a 'true'/'false' meta value. Anything unrecognized takes the fallback."""
  value = get_meta(conn, key)
  if value is None:
    return fallback
  return value.strip().lower() == "true"




def check_schema_version(conn: sqlite3.Connection) -> None:
  """Verify the archive's schema before rendering anything.

  Unlike RxOnly, which warns and serves on when the file is missing, this fails.
  A web app has to come up before the collector has necessarily created the
  archive — startup order isn't its to control — but a person typing this command
  is standing right there, and a terminal that opens onto an empty screen when the
  real answer is "that path is wrong" is worse than one that says so and exits.
  """
  try:
    version = get_meta(conn, "schema_version")
  except sqlite3.Error as e:
    raise SchemaVersionMismatch(
      f"The database at {archive_path()} has no readable meta table "
      f"({e}). Mesh Console reads an archive written by mesh-collector; point "
      f"DB_PATH at one."
    ) from e

  if version is None:
    raise SchemaVersionMismatch(
      f"The database at {archive_path()} does not record a "
      f"schema_version. Mesh Console reads schema {REQUIRED_SCHEMA} or newer, "
      f"written by mesh-collector."
    )

  if not is_compatible(version):
    raise SchemaVersionMismatch(
      f"The database at {archive_path()} is schema {version}; Mesh Console "
      f"needs {REQUIRED_SCHEMA} or a later {REQUIRED_SCHEMA.split('.')[0]}.x. "
      f"Upgrade whichever side is behind — mesh-collector writes the schema, "
      f"this project only reads it."
    )




def open_archive() -> sqlite3.Connection:
  """Open the archive and verify its schema. Called once at startup.

  Everything that can go wrong with the path or the schema goes wrong here, with
  a message naming the path, rather than as an OperationalError from inside a
  widget refresh.
  """
  try:
    conn = get_db_connection()
  except sqlite3.Error as e:
    raise ArchiveUnavailable(
      f"Could not open the archive at {archive_path()}: {e}. "
      f"mesh-collector creates it; point DB_PATH at an existing archive."
    ) from e

  try:
    check_schema_version(conn)
  except Exception:
    conn.close()
    raise

  return conn
