---
name: mpvc
description: Control local and streaming audio/video playback via mpv using the lightweight POSIX mpvc CLI and JSON IPC.
---

# mpvc Media Control Skill

`mpvc` controls `mpv` over a Unix domain socket (`~/.config/mpvc/mpvsocket0` by default).

## Core Rules
- Always use `mpvc getm media-title metadata filename path` when inspecting what track, stream, or style of music is playing (never rely on `media-title` alone).
- Prefer single-roundtrip `getm` queries over `getr` when checking playback or track info.
- Never set volume above `80` unless explicitly requested by the user.

## Commands

### Inspect State (Read-Only)
- Query multiple properties in one socket roundtrip (returns NDJSON):
  `mpvc getm <prop1> <prop2> ...`
  - **Track & Stream:** `media-title`, `metadata`, `filename`, `path`
  - **Playback & Queue:** `pause`, `volume`, `mute`, `playback-time`, `duration`, `playlist-pos`, `playlist-count`
  - **Discovery:** `property-list`
- Single raw property: `mpvc getr <property>`
- Playlist & status: `mpvc playlist` | `mpvc fullplaylist` | `mpvc lofi` | `mpvc status` | `mpvc socklista`

### Playback & Queue
- Queue or start `mpv`: `mpvc add <file-or-url>` | `mpvc playnext <file-or-url>` | `mpvc playnow <file-or-url>`
- Transport: `mpvc toggle` | `mpvc play` | `mpvc pause` | `mpvc stop` | `mpvc next` | `mpvc prev`
- Jump or search queue: `mpvc play <N>` (0-based) | `mpvc splay "<query>"`

### Audio & Chapters
- Volume & mute: `mpvc volume 50` | `mpvc vol -10` | `mpvc mute`
- Chapters: `mpvc clistn` | `mpvc cplay <N>`

## Error Handling
- Exit `2` (no socket) or `3` (idle/no file): run `mpvc add <media>` or `mpvc mpv`.

