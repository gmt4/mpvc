---
title: Configuration
layout: default
last_modified_date: 2026-12-22
---

# Configuration

Running `mpvc-installer config-user` installs the default configuration templates from `docs/config/` into `~/.config/mpvc/` and `~/.config/mpv/`.

## Configuration Files

* **`~/.config/mpvc/mpvc.conf`** — Core settings for `mpvc`, socket paths, and companion scripts (see [mpvc.conf](man/man1/mpvc.conf.html)).
* **`~/.config/mpv/mpv.conf`** — Playback defaults, audio/video flags, and IPC socket setup for `mpv`.
* **`~/.config/mpvc/yt-dlp.conf`** — Streaming quality, format selection, and caching rules for `yt-dlp`.
* **`~/.config/mpvc/bash_aliases.mpvc`** — Optional shell aliases (such as `m` and `mx`) to speed up daily CLI usage.
* **`$TERM` Setup** — A terminal emulator with 256-color and Sixel support (`xterm-256color` / `vt340`) is recommended for rendering album art in `mpvc-tui`, though configured outside `mpvc`.

## Quick Setup

### Automated (Recommended)
Use `mpvc-installer` to populate user configuration files safely:

```sh
mpvc-installer config-user
```

### Manual Symlink Setup
If you cloned the repository locally and want your configs to track upstream updates via `git pull`:

```sh
cd mpvc/
mkdir -p ~/.config/mpvc ~/.config/mpv
ln -sf "$PWD/docs/config/mpvc.conf" ~/.config/mpvc/
ln -sf "$PWD/docs/config/yt-dlp.conf" ~/.config/mpvc/
ln -sf "$PWD/docs/config/mpv.conf" ~/.config/mpv/
```
