"""The palette, taken from RxOnly's web stylesheet.

**Why this file exists.** mesh-console and RxOnly are two mediums showing one
archive, and until now the console inherited whatever theme Textual shipped while
the web app carried its own palette — so the two looked unrelated rather than
like one suite. Every colour below comes from the corresponding CSS custom property
in `rxonly/rxonly/web/static/css/rxonly.css`, converted from `oklch()` to sRGB hex
because Textual has no `oklch()`.

**The mapping is one-to-one and deliberately boring for the four backgrounds**:
`--color-bg-surface` in that stylesheet is `$rx-bg-surface` here, same value. When
one moves, move the other; the comment beside each entry is the source it was
converted from, so the check is mechanical rather than a matter of taste.

**Every foreground is that property's hue and chroma at a different lightness**, and
they say so: they are marked `lifted from` rather than named outright. A `lifted`
entry still has to be honest about itself — its hex must be what its own `oklch()`
converts to, its *hue* must be exactly the hue of the property it names, and the
property must still exist in rxonly.css with a different value — so the divergence is
asserted rather than merely tolerated. The one number that produced all of them is in
the note below. `testbed/tests/test_readability.py` checks all three forms.

**Five roles have no counterpart in the web interface**, because RxOnly has
nothing that plays them: the accent bar on a message this device sent, a failed
send, the connection banner, a node's short name standing beside its id in the
log viewer, and the shading on alternating rows of the two sidebar lists. Those are
derived rather than borrowed — same lightness band and the same modest chroma as the
palette, so they read as part of it. They are marked `derived` below.
"""

from __future__ import annotations

from textual.theme import Theme


# --- dark, from rxonly.css's `@media (prefers-color-scheme: dark)` block -------

DARK_PALETTE = {
  "rx-bg-app":          "#0D0600",  # --color-bg-app          oklch(0.1309 0.0271 81.12)
  "rx-bg-surface":      "#0D0904",  # --color-bg-surface      oklch(0.1448 0.0141 81.12)
  "rx-bg-surface-alt":  "#262422",  # --color-bg-surface-alt    oklch(0.2617 0.0047 67.62)
  "rx-bg-below-surface":"#2D2822",  # --color-bg-below-surface  oklch(0.28 0.0121 73.06)
  "rx-bg-row-stripe":   "#130E08",  # derived  oklch(0.168 0.0147 72.24) — see the note below
  "rx-text-primary":    "#52A1BC",  # lifted from --color-text-primary  oklch(0.67 0.0873 222.49)
  "rx-text-secondary":  "#A9E2DD",  # lifted from --color-text-secondary  oklch(0.8732 0.059 189.29)
  "rx-text-muted":      "#5F767E",  # lifted from --color-text-muted    oklch(0.55 0.030 222.5)
  "rx-link":            "#7EC1CD",  # lifted from --color-link          oklch(0.77 0.07 210)
  "rx-accent-node":     "#FEC455",  # lifted from --color-accent-node   oklch(0.8529 0.1422 81.12)
  "rx-accent-node-dim": "#AB9163",  # derived  oklch(0.67 0.07  81.12) — see the note below
  "rx-accent-channel":  "#D44336",  # lifted from --color-accent-channel  oklch(0.5885 0.1835 29.03)
  "rx-outbound":        "#58C69B",  # derived  oklch(0.75 0.12  165)
  "rx-warning":         "#FE9557",  # derived  oklch(0.77 0.148 50) — see the note below
  "rx-error":           "#F25D53",  # derived  oklch(0.67 0.185 27)
  "rx-on-accent":       "#0D0600",  # derived — see the note below
}

# --- light, from the `prefers-color-scheme: light` block ----------------------

LIGHT_PALETTE = {
  "rx-bg-app":          "#F5F3F2",  # --color-bg-app            oklch(0.9659 0.0027 66.71)
  "rx-bg-surface":      "#F0ECE8",  # --color-bg-surface        oklch(0.9451 0.0074 73.06)
  "rx-bg-surface-alt":  "#EEE8E0",  # --color-bg-surface-alt    oklch(0.9332 0.0121 73.06)
  "rx-bg-below-surface":"#D6D0C8",  # --color-bg-below-surface  oklch(0.8591 0.0121 73.06)
  "rx-bg-row-stripe":   "#ECE6DF",  # derived  oklch(0.928 0.0121 73.06) — see the note below
  "rx-text-primary":    "#0B817B",  # lifted from --color-text-primary  oklch(0.5439 0.092 189.29)
  "rx-text-secondary":  "#1C738D",  # lifted from --color-text-secondary  oklch(0.518 0.0873 222.49)
  "rx-text-muted":      "#658D9B",  # lifted from --color-text-muted    oklch(0.6195 0.0489 222.5)
  "rx-link":            "#5C9EAA",  # lifted from --color-link          oklch(0.66 0.07 210)
  "rx-accent-node":     "#8F6705",  # lifted from --color-accent-node   oklch(0.54 0.110 81.12)
  "rx-accent-node-dim": "#9D8250",  # derived  oklch(0.62 0.075 81.12) — see the note below
  "rx-accent-channel":  "#C24437",  # lifted from --color-accent-channel  oklch(0.5602 0.1641 29.03)
  "rx-outbound":        "#097C59",  # derived  oklch(0.52 0.107 165)
  "rx-warning":         "#AD5004",  # derived  oklch(0.54 0.141 50) — see the note below
  "rx-error":           "#BE2323",  # derived  oklch(0.52 0.19  27)
  "rx-on-accent":       "#0D0600",  # derived — dark in both palettes, see below
}

# **Every foreground in both palettes is RxOnly's own colour at a different
# lightness: +0.05 in the dark palette, −0.06 in the light one, and nothing else
# moves.** Jason read both themes on the pi over SSH and reported the same fault in
# each — "it still kind of looks like it has a haze on it, like the contrast is a
# little too low across the entire terminal", and the light theme "looking a little
# low-contrasty" beside it. That was true and it was measurable: in the light palette
# body text sat at **3.36:1** against the page, muted at 2.58:1 and both accents
# around 3.6:1, so almost every character on screen was in one narrow band a little
# above the 3:1 floor. The dark palette had the same shape one step up.
#
# **A uniform shift of `oklch()` lightness is the only way to do this that keeps the
# palette's own arguments intact.** This file is a set of colours that have been
# argued into place *against each other* — warning must stay clear of error, body text
# must not close on the link colour, the short name must sit between the timestamp and
# the node id — and every one of those arguments is an OKLab distance. Moving all the
# foregrounds by the same amount in L, at unchanged hue and chroma, preserves every
# pairwise distance *exactly*. So none of the notes below had to be renegotiated: the
# whole palette got brighter (or darker) without a single pair getting nearer.
#
# What it buys, page contrast before → after:
#
#            dark                        light
#   primary  5.69 → 6.89:1               3.36 → 4.28:1
#   muted    3.44 → 4.20:1               2.58 → 3.25:1
#   channel  3.61 → 4.46:1               3.55 → 4.55:1
#   node    10.74 → 12.69:1              3.63 → 4.62:1
#
# **Two entries could not take the whole shift at full chroma and were clipped to the
# sRGB gamut boundary**, which is the one place the "hue and chroma unchanged" claim
# bends: `rx-warning` dark from 0.16 to 0.148, and `rx-accent-node` light from 0.12 to
# 0.110. Both are within 8% of their chroma, both cost a distance that was not
# load-bearing (dark warning-to-node 0.117 → 0.114, light node-to-name 0.092 → 0.087,
# and 0.10 is this file's floor for two runs that mean different things), and clipping
# rather than exceeding the gamut is mandatory: an out-of-gamut `oklch()` is one a
# browser and this file's own hex conversion would clip differently, which is exactly
# the drift the mapping exists to prevent.
#
# **A terminal is a fair reason for the two mediums to differ here rather than a
# workaround**, and it now applies to both themes rather than only the dark one. The
# same value is thinner on screen in a terminal than in a browser — one weight, no
# subpixel positioning, a fixed cell — so a stroke that carries in a browser at 3.4:1
# does not carry here. This was the argument for lifting the two dark text entries in
# 2026-08, and the light theme was left out of it on the grounds that a bright page is
# a bright page in both mediums. That was the wrong half to protect: thin *dark*
# strokes on a near-white page lose more to a terminal's rendering than thin light
# ones do, and the light palette was the lower of the two to begin with.
#
# **The one cost, and it is the reason a bigger shift was not taken:** light body text
# lands at 4.28:1, still short of WCAG AA's 4.5:1 for body text. Reaching it needs
# −0.07 rather than −0.06, which starts clipping chroma off `rx-text-primary` as well
# and darkens the whole palette further than "slightly" — Jason's word. RxOnly is
# untouched and still carries the original values; the numbers above are the case for
# mirroring this there, and that is a separate decision about a deployed site.

# **`rx-text-muted` is the one entry whose chroma moved on purpose**, from 0.0654 to
# 0.030 in the dark palette only, and it is the second half of what Jason reported:
# the log viewer's datetime stamps and the `Node` prefix "are dimmed, which is nice,
# but they are a little on the blue/red end of the spectrum — those need to be
# desaturated to grey a little bit". Both of those runs are this colour
# (`.log-stream--time` and `.log-stream--record`), so one entry answers both.
#
# **Only the dark palette, because chroma is not equally loud against the two pages.**
# The same 0.0654 that reads as a neutral cool grey against a near-white page reads as
# a blue against a near-black one, where it is the most saturated thing in a column of
# dim text. The light entry keeps its chroma and takes the lightness shift alone.
#
# It is a desaturation rather than a neutral: hue stays at 222.5, so this is still the
# palette's cool cast with the volume down rather than a grey imported from outside it.
# The recession survives and improves — muted-to-body-text goes 0.122 → 0.133 in
# OKLab, and muted-to-`rx-accent-node-dim`, the other run in the same log line, goes
# 0.175 → 0.153, both comfortably past the 0.10 floor.

# `rx-bg-row-stripe` is the shading on alternating rows of the channel and node lists,
# and it exists because the version that was mixed on the fly was invisible in the
# light theme. The rule was `$rx-bg-surface-alt 25%`, which is what RxOnly mixes for
# `.channels-list li:nth-child(odd)` and its nodes twin — and mirroring the *recipe*
# turned out not to mirror the *result*. Measured as OKLab lightness off the surface
# the rows sit on, that wash is a step of **0.032 in the dark palette and 0.0025 in the
# light one**: thirteen times less, which is nothing. So the light sidebar read as one
# flat slab with no alternation in it, which is the second half of what Jason saw.
#
# An opaque colour per theme rather than a percentage, because a percentage cannot be
# tuned per theme — Textual's stylesheet has no way to ask which palette is loaded, and
# the palette is the layer that knows.
#
# **The dark entry is not a new colour: it is the one the mix was already producing,
# written down.** `$rx-bg-surface-alt 25%` over `rx-bg-app` paints #130E08, which is
# `oklch(0.168 0.0147 72.24)` — so the dark rows are exactly where Jason asked them to
# stay: "I want to keep the alternating colors of the channels and nodes rows". The
# light entry is that step of 0.0379 in lightness taken the other way off its own page,
# at `rx-bg-surface-alt`'s chroma and hue, which is what the mix would have reached for.
# The two land within a degree of each other in hue and within 0.003 in chroma, so the
# stripe is one quiet warm shading in both themes rather than two colours.
#
# **The stripe is also the only fill left in the sidebar, which is the other half of
# the fix**; the two lists no longer paint a background of their own. See the note on
# `#channels, #nodes` in mesh_console.tcss, which has the arithmetic for the slab that
# was there and why it was worse in the light theme.

# `rx-accent-node` moved in the light palette on 2026-08-13, and rxonly.css moved
# first: the full reasoning is in the comment there. The short of it is that the light
# entry was the dark entry copied — 0.8042 against 0.8029 — and had never been checked
# against a near-white page, where it managed **1.69:1**. This suite's word for "a
# node" was therefore unreadable in the light theme in both interfaces at once: every
# sidebar row here, every `.node-link` there, and every node id in the log viewer.
#
# **That fix put it at lightness 0.60 and called it a gamut floor, and the floor was
# the value's, not the hue's.** Below 0.60 the *chroma* leaves sRGB, not the colour —
# so the way past it is to give chroma up rather than lightness, which is what the
# terminal lift above does: 0.54 at chroma 0.110, against a boundary of 0.1115. 4.62:1
# now, and still the same yellow. rxonly.css keeps 0.60 and 0.12, which is the most it
# can have while a browser and this file still agree on what the colour is.
#
# Found by the suite testbed, which is also where the arithmetic above is asserted.

# `rx-warning` was `oklch(… 70)` in both palettes and moved to hue 50 on 2026-08-07.
# It was an amber sitting eleven degrees of hue off `--color-accent-node`, which is
# this interface's yellow for *a node* — and the log viewer puts the two on screen
# together, `[WARNING]` in the marker column and node ids through the message beside
# it. In the dark palette they were 0.060 apart in OKLab, which is a few times the
# just-noticeable difference and nowhere near far enough for two runs that mean
# unrelated things. At hue 50 the dark pair is 0.114 apart, and orange is what
# `[WARNING]` should have looked like anyway. Jason's, having read one.
#
# The cost is on the other side, and it is real: hue 50 walks toward `rx-error` at
# hue 27, so the light palette's warning-to-error distance falls from 0.137 to 0.084.
# That is still well clear, the two levels are also told apart by the word inside the
# brackets, and the light entry buys back some legibility on the way — 4.55:1 against
# `rx-bg-surface` where the old amber managed 3.16:1.

# **The reds and oranges are the tightest family here, and the uniform lift is what
# let them move at all.** `rx-accent-channel` was the other genuinely dim entry at
# 3.61:1 dark, and it had been looked at and deliberately left alone: lifting it on its
# own to 0.60 closed the gap to `rx-error` from 0.082 to 0.060 — the same distance the
# note above rejects as "nowhere near far enough" — and moving `rx-error` to keep that
# gap then closed `rx-warning`/`rx-error` in turn. Every lift in this family cost a
# distance something else depended on.
#
# Shifting all three together costs none of them. Channel is 4.46:1 dark and 4.55:1
# light now, and channel-to-error is 0.082 dark and 0.048 light — the same two numbers
# as before, because a common shift in L cannot change them. Those two are under this
# file's 0.10 floor and were before; what tells a channel name from an error is that
# one is a short label in a sidebar and the other is a bracketed word in a log column,
# which is the argument that has always been carrying them.

# `rx-accent-node-dim` is `rx-accent-node` with the volume down, and it exists for one
# shape: a node named twice in a row, the second naming quieter than the first. Same hue
# in both themes — 81.12, this suite's word for "a node" — at about half the chroma and
# a lightness that steps toward the page rather than away from it. So it is recognisably
# the node colour and recognisably not the loud one, which is the whole job: the pair is
# one node and the first half is the anchor.
#
# **Two runs take it, and the second arrived 2026-08-27.** The first is the short name
# the collector puts after a node id in the tidy log, the `(96cf)` in
# `Node !ccc696cf (96cf)`. The second is the short name after a long one on a message's
# top row — `MBinNC Mobile 6 v4 2670 [NCMesh.net] (MBM6)`, where the whole forty
# characters used to be one flat accent. See `.message-header--node-short` in the
# stylesheet: the argument is the one written above, and finding it a second time is
# what makes it the entry's reason rather than the log viewer's.
#
# It is derived rather than borrowed because RxOnly never dims the second naming — it
# has the same `Long Name (SHORT)` in its own message list and gives the run one
# `--color-accent-node`, and `.node-link` is a name *or* an id, one run, accent whole.
#
# **The lightness moves in opposite directions between the two themes, and that is
# the point of having two entries rather than one.** Dark goes down from the accent
# (0.8529 → 0.67) and light goes *up* (0.54 → 0.62), because receding means toward
# the surface and the surfaces are at opposite ends. The light value is the one that
# needed care: it has to stay clear of `rx-text-muted`, which is the colour of the
# timestamp on the same line, and the two sit 0.117 apart in OKLab with 3.11:1 against
# `rx-bg-surface` against muted's 3.06:1 — a real but slim ordering, and the one the
# testbed asserts. Dark is 6.58:1.
#
# The message row put the same pair on `rx-bg-app` instead, since the message list
# paints no background of its own, and the ordering holds there too: 3.31:1 against
# muted's 3.25:1, 6.67:1 dark. Same slim margin, same direction — the entries move
# together off either background because the two differ by 0.0139 in lightness.

# `rx-on-accent` is the text colour that sits on the row cursor, and it is dark in
# both palettes rather than inverting like everything else. **It used to be able to
# say that the background under it does not invert either**: the cursor's background
# is `--color-link`, which rxonly.css defines as the same `oklch(72% 0.07 210)` in
# both of its theme blocks. The terminal lift ended that — `rx-link` is 0.77 here in
# the dark palette and 0.66 in the light one — so the reason is now the weaker one
# that both of those are light enough for dark text: 9.97:1 and 6.64:1. Textual's own
# `auto` picks white for this, which is nearer 2:1 in both.

# `--color-bg-below-surface` was what `.device-bar` took in rxonly.css, and it is the
# one entry here whose story has run backwards. It was defined only in that
# stylesheet's light theme until 2026-08-06, so the web's dark device bar fell back to
# the page background; it gained a dark value that day, `oklch(0.28 0.0121 73.06)`,
# chosen to reproduce the light theme's bar-to-page separation of 1.38:1.
#
# **Equal separation turned out not to mean equal weight.** A band lighter than a
# near-black page emits; the same ratio darker than a light page recedes. So the web
# header now takes `--color-bg-header` — a variable that had been defined in both
# themes and used by nothing — at a third of that separation in the dark, and this
# console's own header stopped being a filled band at all and became a rule in
# `$rx-bg-surface-alt`, matching the sidebar divider.
#
# What is left using this colour is the message list's cursor, here and nowhere on
# the web. The mapping is still one-to-one and the value still matches; it is simply
# read from this side only. Chosen for it because it is the one background in the
# palette that steps the *same* distance off the page in both themes, which is the
# property that made it wrong for a header and right for a row.
#
# `rx-bg-row-stripe` above is the same idea reached from the other end, and the two
# are worth reading together: that entry could not be one value in both themes and had
# to be tuned twice, because it is measured off the page rather than the page's own
# distance off something else.


def _theme(name: str, palette: dict[str, str], *, dark: bool) -> Theme:
  """One theme from one palette.

  `text` and `text-muted` are overridden because Textual derives them from the
  background as an auto-contrast percentage, which is a reasonable default and
  not this palette: RxOnly's body text is `--color-text-primary` and its muted
  text is a specific dim teal, not a transparency of the foreground. Everything
  else Textual derives is left alone.
  """
  return Theme(
    name=name,
    dark=dark,
    background=palette["rx-bg-app"],
    surface=palette["rx-bg-surface"],
    panel=palette["rx-bg-surface-alt"],
    foreground=palette["rx-text-primary"],
    # The interactive accent — borders, the row cursor, focus. RxOnly's link
    # colour, which is the same job in the same suite.
    primary=palette["rx-link"],
    secondary=palette["rx-text-secondary"],
    # What a focused input is outlined in, in both mediums: RxOnly's node search
    # input takes `border-color: var(--color-accent-node)` on focus.
    accent=palette["rx-accent-node"],
    success=palette["rx-outbound"],
    warning=palette["rx-warning"],
    error=palette["rx-error"],
    variables={
      **palette,
      "text": palette["rx-text-primary"],
      "text-muted": palette["rx-text-muted"],
    },
  )


def palette_for(dark: bool) -> dict[str, str]:
  """The `$rx-*` values a stylesheet needs, for a dark or a light surround.

  Exists so nothing outside this file has to know which of the two dictionaries
  above is which. Its caller is `MeshConsoleApp.get_css_variables`, which supplies
  these underneath whatever theme is active — see the comment there for why a
  stylesheet written against `$rx-*` cannot be left depending on one being.
  """
  return DARK_PALETTE if dark else LIGHT_PALETTE


RXONLY_DARK = _theme("rxonly-dark", DARK_PALETTE, dark=True)
RXONLY_LIGHT = _theme("rxonly-light", LIGHT_PALETTE, dark=False)

# Dark is the default because it is the one the web interface is usually looked
# at in and the one Jason compared against. Both are registered, so the built-in
# command palette can switch between them without this file changing.
DEFAULT_THEME = RXONLY_DARK.name

THEMES = (RXONLY_DARK, RXONLY_LIGHT)
