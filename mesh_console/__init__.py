# mesh_console/__init__.py
# This file marks the mesh_console directory as a Python package.

# **The version, and the only copy of it the running program can read.**
#
# There is no `[build-system]` here and the project is not installed — the console
# runs from a checkout, over SSH, through `scripts/run_console.py` — so
# `importlib.metadata.version("mesh-console")` raises PackageNotFoundError and
# pyproject's `version` field is unreadable at runtime. That field stayed at the
# 0.1.0 of the initial commit for the whole life of the project for exactly that
# reason: nothing ever read it, so nothing ever forced it to be true. It is now
# kept in step with this by hand, and this is the side that matters.
#
# 1.0.0 rather than a number continuing from 0.1.0, and deliberately nothing like
# 0.10.0: the menu prints this one line above the archive's schema version, and two
# similar-looking numbers next to each other invite the reading that they are the
# same kind of fact. They are not related at all. The collector shows what that
# confusion looks like — its package says 0.5.0 while its schema says 0.10.0.
#
# **1.12.2 is Jason's number and it is not the one this file would have reached on its
# own.** 1.0.0 was the only value this ever held: the checkout, the pi and pyproject all
# read 1.0.0 on 2026-08-27, and the ask that day was for `1.12.2` in as many words — a
# jump of twelve minors and a patch, not the PATCH the rule below would have applied.
# Recorded rather than reconciled: the number a reader sees in the menu is the one the
# person who reads it asked for, and a version's only job is to be the same on both
# sides of a conversation about it. What it does mean is that nothing can be inferred
# from the distance between two of these; the git log is the only account of what
# changed between them, which was already true and is now visibly true.
#
# What forces a bump: this is displayed in the ctrl+p menu, so a stale number is
# visible in the interface rather than buried in a file nobody opens. MINOR for a
# view or command that did not exist before, PATCH for a fix, MAJOR when the shape
# of the interface changes. The same spirit as the rule mesh-collector's schema.sql
# writes down for the schema, which is the one version in this suite that has never
# been allowed to rot — because it has a consumer.
__version__ = "1.12.2"
