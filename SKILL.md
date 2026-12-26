---
name: mpv-ipc
description: Control audio and video playback via mpv JSON IPC commands.
---

# mpv JSON IPC Guide

When running a tool, set "cmd" to either a single JSON command object {"command": [...]} or a JSON array of up to 8 command objects for batch queries.

## Rules
- Batch related read queries into a single JSON array to minimize steps.
- Keep volume at 80 or below unless explicitly asked to go higher.
- Use only the exact command names and properties listed below.

## Inspection (get_property)
- Track & media info: `media-title`, `metadata`, `filename`, `path`, `idle-active`
- Player state: `pause`, `volume`, `mute`, `speed`, `playback-time`, `duration`, `percent-pos`
- Lists & streams: `playlist`, `playlist-pos`, `playlist-count`, `chapter`, `chapter-list`, `track-list`
- Example batch query: `[{"command":["get_property","media-title"]},{"command":["get_property","volume"]},{"command":["get_property","pause"]}]`

## Playback & Controls
- Play / pause / mute: `{"command":["cycle","pause"]}`, `{"command":["cycle","mute"]}`, `{"command":["set_property","pause",true]}`
- Stop & skip: `{"command":["stop"]}`, `{"command":["playlist-next"]}`, `{"command":["playlist-prev"]}`
- Jump to item/chapter (0-based integer): `{"command":["set_property","playlist-pos",0]}`, `{"command":["set_property","chapter",2]}`
- Switch audio/subtitle track (integer ID from `track-list`): `{"command":["set_property","aid",1]}`, `{"command":["set_property","sid",2]}`
- Volume & speed: `{"command":["set_property","volume",50]}`, `{"command":["set_property","speed",1.25]}`
- Seeking (seconds): `{"command":["seek",15,"relative"]}`, `{"command":["seek",120,"absolute"]}`
- Load stream or cached file: `{"command":["loadfile","https://...","replace"]}` or `"append-play"` (only use `https://` URLs provided by the user, `~/.config/mpvc/ytdl-archive/` paths; never invent URLs)


