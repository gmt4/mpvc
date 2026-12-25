---
name: mpvc
description: Control audio and video playback through the local IPC socket.
---

# Media Control Guide

Send commands over the mounted Unix domain socket (`~/.config/mpvc/mpvsocket0` by default).

## Rules
- Fetch multiple fields together with `mpvc getm media-title metadata filename path` when checking what is playing.
- Prefer single-roundtrip `getm` calls over individual property lookups.
- Keep volume at 80 or below unless asked to go higher.
- Run only allowed socket subcommands; never attempt to launch the player binary directly.

## Inspection & Quality
- Batch state query: `mpvc getm <prop1> <prop2> ...`
  - Track tags: `media-title`, `metadata`, `filename`, `path`
  - Player state: `pause`, `volume`, `mute`, `playback-time`, `duration`, `playlist-pos`, `playlist-count`
  - Discovery: `property-list`
- Single field: `mpvc get <property>` | `mpvc getr <property>`
- Queue & audio profile: `mpvc playlist` | `mpvc fullplaylist` | `mpvc status` | `mpvc socklista` | `mpvc lofi` | `mpvc hifi`

## Playback & Audio
- Queueing: `mpvc add <file-or-url>` | `mpvc playnext <file-or-url>` | `mpvc playnow <file-or-url>`
- Transport: `mpvc toggle` | `mpvc play` | `mpvc pause` | `mpvc stop` | `mpvc next` | `mpvc prev`
- Search & index: `mpvc play <N>` (0-based) | `mpvc splay "<query>"` (case-insensitive) | `mpvc sPlay "<query>"` (case-sensitive)
- Volume & chapters: `mpvc volume 50` | `mpvc vol -10` | `mpvc mute` | `mpvc clistn` | `mpvc cplay <N>`

## Idle Recovery
- If the queue is empty or idle (exit code 3), start playback with `mpvc add <media>` or `mpvc lofi`.

