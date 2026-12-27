---
name: mpvc-ai
description: Control audio and video playback via mpvc-ai sandboxed JSON IPC commands.
version: 2.0
---

# mpv IPC Tool Guide
Set `"cmd"` to `{"command":[...]}` or a batch array `[{"command":[...]},...]` (max 8; never wrap array in `{"command":...}`).

Rules:
- Batch related `get_property` calls in one array.
- For music/genre/track info, batch `media-title`, `path`, and `metadata`.
- Max volume 80 unless user explicitly requests higher.
- Only use URLs pasted by user.

Archive & Load:
- `["play_archive", "<query>", "append-play"|"append"|"replace"]`
- `["find_archive", "<query>"]` (`""` lists all)

Read (`["get_property", "<prop>"]`):
- Media: `media-title`, `metadata`, `filename`, `path`, `idle-active`
- State: `pause`, `volume`, `mute`, `speed`, `playback-time`, `duration`, `percent-pos`
- Lists: `playlist`, `playlist-pos`, `playlist-count`, `chapter`, `chapter-list`, `track-list`

Control:
- `["cycle", "pause"|"mute"|"loop-playlist"|"loop-file"]`
- `["set_property", "pause"|"mute", true|false]`
- `["set_property", "volume", 0..80]` | `["set_property", "speed", 0.25..4.0]`
- `["set_property", "playlist-pos"|"chapter"|"aid"|"sid"|"vid", <0-based-int>]`
- `["stop"]` | `["playlist-next"]` | `["playlist-prev"]`
- `["seek", <seconds>, "relative"|"absolute"|"absolute-percent"]`

