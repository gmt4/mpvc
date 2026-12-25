# 🎧 mpvc

![GitHub](https://img.shields.io/github/license/gmt4/mpvc)
![GitHub Release Date](https://img.shields.io/github/release-date/gmt4/mpvc)
![GitHub release (latest by date)](https://img.shields.io/github/v/release/gmt4/mpvc)
![GitHub top language](https://img.shields.io/github/languages/top/gmt4/mpvc)
![GitHub lines of Code](https://sloc.xyz/github/gmt4/mpvc/?category=code)
[![Website](https://img.shields.io/website?url=https%3A%2F%2Fgmt4.github.io%2Fmpvc%2F)](https://gmt4.github.io/mpvc)

An elegant, lightweight, mpc-like command-line and web controller for the mpv media player, built on POSIX shell scripts and Unix sockets.

> ⚠️ **Project Status:** Active development, issue tracking, and the latest version live in [`gmt4/mpvc`](https://github.com/gmt4/mpvc). Tagged major releases are synced directly to the upstream repository [`lwilletts/mpvc`](https://github.com/lwilletts/mpvc) to maintain continuity for downstream package managers ([Project origin & story](https://gmt4.github.io/mpvc/logbook.html)).

[🌐 Watch the Demo](https://gmt4.github.io/mpvc/)

## ⚡ Installation

The `mpvc-installer` quickstart automated install runs strictly in user-space (no sudo/root access).
To verify your setup anytime run `mpvc-installer quickstart-ck`, or run `mpvc-installer quickstart-rm` to remove it cleanly (source [mpvc-installer(1)](https://gmt4.github.io/mpvc/man/man1/mpvc-installer.html)).

```bash
curl -fsSLO https://github.com/gmt4/mpvc/raw/master/extras/mpvc-installer;
# take your time to review the mpvc-installer for peace-of-mind
env BINDIR="$HOME/bin" /bin/sh ./mpvc-installer quickstart
```

*Prefer using package managers like Homebrew, Nix, Arch, Debian, RPM, Pkg, Gentoo, or BSD? See the **[Detailed Installation steps in docs/README.md](docs/README.md#installation)** or build natively from **[docs/packaging/](docs/packaging/)**.*

---

## 🚀 Quickstart Guide

Note you can use `m/mx` instead of `mpvc/mpvc-fzf` when typing on the CLI, these are setup by `mpvc-installer`.

### 1. Base Player Controls (mpvc)
```bash
mpvc add http://somafm.com/lush.pls # Start playing SomaFM lush
mpvc pause                          # Pause playback
mpvc play 0                         # Play playlist entry 0
mpvc vol 30                         # Set volume to 30%
mpvc next                           # Play next track in the playlist

mpvc toggle                         # Toggle playback state (play/pause)
mpvc togglev                        # Toggle video playback state (on/off)
mpvc togglei                        # Toggle idle playback state (once/always/off)
find -name "*.mp3" | mpvc load      # Pipe local directories into the active queue
```

### 2. Interactive Search Controls (mpvc-fzf)
```bash
mpvc-fzf -f         # Launch fzf to visually manage your current playlist queue
mpvc-fzf -p 'query' # Search and play Invidious/YouTube videos
mpvc-fzf --rp       # Search and play live RadioParadise audio feeds
mpvc-fzf --lofi     # Search and play live Lo-Fi audio feeds
mpvc-fzf --somafm   # Search and play live SomaFM audio feeds
```

### 3. Web Browser Control (mpvc-web)

```bash
mpvc-web -c start       # Start, and open `http://localhost:8888` in your browser
mpvc-web -c start -s1   # Start, and open `https://localhost:8443` in your browser
```

*Looking for high-level script wrappers, playlist stashes, or advanced command examples? Check out the **[Complete Usage Examples in docs/README.md](docs/README.md#git)**.*

---

## 🌊 Ambient Composition: Lush Minor-9th Swells + Rolling Surf

Can you guess what this piece of code does without running it?

```sh
mpvc mpv single yes playnow "av://lavfi:anoisesrc=color=brown:amplitude=0.28^C=22050,lowpass=f=280,volume='0.55+0.45*sin(2*PI*0.07*t)':eval=frame,aformat=channel_layouts=stereo[rain];aevalsrc='0.16*(sin(2*PI*(eq(floor(mod(t/8,4)),0)*110+eq(floor(mod(t/8,4)),1)*87.31+eq(floor(mod(t/8,4)),2)*130.81+eq(floor(mod(t/8,4)),3)*82.41)*t)+0.8*sin(2*PI*(eq(floor(mod(t/8,4)),0)*164.81+eq(floor(mod(t/8,4)),1)*130.81+eq(floor(mod(t/8,4)),2)*196+eq(floor(mod(t/8,4)),3)*123.47)*t)+0.7*sin(2*PI*(eq(floor(mod(t/8,4)),0)*196+eq(floor(mod(t/8,4)),1)*164.81+eq(floor(mod(t/8,4)),2)*246.94+eq(floor(mod(t/8,4)),3)*164.81)*t)+0.6*sin(2*PI*(eq(floor(mod(t/8,4)),0)*246.94+eq(floor(mod(t/8,4)),1)*220+eq(floor(mod(t/8,4)),2)*293.66+eq(floor(mod(t/8,4)),3)*196)*t)+0.5*sin(2*PI*(eq(floor(mod(t/8,4)),0)*329.63+eq(floor(mod(t/8,4)),1)*261.63+eq(floor(mod(t/8,4)),2)*392+eq(floor(mod(t/8,4)),3)*293.66)*t))*pow(sin(PI*mod(t,8)/8),2)|0.16*(sin(2*PI*((eq(floor(mod(t/8,4)),0)*110+eq(floor(mod(t/8,4)),1)*87.31+eq(floor(mod(t/8,4)),2)*130.81+eq(floor(mod(t/8,4)),3)*82.41)+0.5)*t)+0.8*sin(2*PI*((eq(floor(mod(t/8,4)),0)*164.81+eq(floor(mod(t/8,4)),1)*130.81+eq(floor(mod(t/8,4)),2)*196+eq(floor(mod(t/8,4)),3)*123.47)+0.5)*t)+0.7*sin(2*PI*((eq(floor(mod(t/8,4)),0)*196+eq(floor(mod(t/8,4)),1)*164.81+eq(floor(mod(t/8,4)),2)*246.94+eq(floor(mod(t/8,4)),3)*164.81)-0.5)*t)+0.6*sin(2*PI*((eq(floor(mod(t/8,4)),0)*246.94+eq(floor(mod(t/8,4)),1)*220+eq(floor(mod(t/8,4)),2)*293.66+eq(floor(mod(t/8,4)),3)*196)+0.5)*t)+0.5*sin(2*PI*((eq(floor(mod(t/8,4)),0)*329.63+eq(floor(mod(t/8,4)),1)*261.63+eq(floor(mod(t/8,4)),2)*392+eq(floor(mod(t/8,4)),3)*293.66)+0.5)*t))*pow(sin(PI*mod(t,8)/8),2)':c=stereo:s=22050,lowpass=f=850,aecho=0.8:0.9:280:0.45[pad];[rain][pad]amix=inputs=2:normalize=0,afade=t=in:st=0:d=4,asplit[out1][viz];[viz]showwaves=s=854x480:r=15:mode=cline:colors=0x5fd7ff|0xaf87ff,format=yuv420p[out0]"
```

**Spoiler:** With zero audio files, zero streaming links, and zero network access, this synthesizes an endless ambient soundscape from pure math—blending rolling brown-noise surf with slow, polyphonic Am9 synth swells rotating 4-chord synth progression (Am9 → Fmaj7 → Cmaj9 → Em7), rendering a live 480p waveform visualizer in soft green, blue, and violet tones against a black canvas, and looping it indefinitely.

*(Prefer audio-only with zero video window? Strip `,asplit[out1][viz];[viz]showwaves=...[out0]` from the end.)*

If you like what you hear (and see), freeze the entire session into a recallable stash:

```sh
mpvc stash push ambient-waves
# Recall it anytime later with:
mpvc stash apply ambient-waves
```

## 🎛️ Companion Tools

*   **mpvc:** Core CLI interface for absolute playback, queue sequencing, and scripting.
*   **mpvc-ai:** Experimental LLM interface using a local 3B model and `SKILL.md` inside an offline Podman pod.
*   **mpvc-fzf:** Interactive fuzzy-finder integration to look up tracks and online streams.
*   **mpvc-tui:** Terminal-user-interface console to display tracks and desktop notifications.
*   **mpvc-web:** web-based-interface to manage mpvc from any device running web-browser.

*To see the full breakdown and capabilities of each tool script, read our **[Overview in docs/README.md](docs/README.md#overview)**.*

### Screenshots

<details>
<summary>mpvc-fzf running on macOS <i>(click to view screenshot)</i></summary>

![mpvc-fzf on macOS](../../blob/master/docs/assets/mpvc-fzf-mac.jpg)
</details>

<details>
<summary>mpvc-tui -T: running the mpvc TUI (with albumart) <i>(click to view screenshot)</i></summary>

![mpvc-tui -T screenshot](../../blob/master/docs/assets/mpvc-tui-new.png)
</details>

<details>
<summary>mpvc-tui -T: running the mpvc TUI <i>(click to view screenshot)</i></summary>

![mpvc-tui -T screenshot](../../blob/master/docs/assets/mpvc-tui.png)
</details>

<details>
<summary>mpvc-fzf -f: running with fzf to manage the playlist <i>(click to view screenshot)</i></summary>

![mpvc-fzf screenshot](../../blob/master/docs/assets/mpvc-tui-arch.png)
</details>

<details open>
<summary>mpvc-tui -n: running with mpvc-fzf and desktop notifications on the upper-right corner <i>(click to view screenshot)</i></summary>

![mpvc tui+fzf+notifications screenshot](../../blob/master/docs/assets/mpvc-tui-fzf.png)
</details>

---

## ⚙️ System Requirements

*  **Required:** POSIX-compliant shell (`sh`), `mpv`, `socat`.
*  **Recommended:** `fzf`, `yt-dlp`, `mpv-mpris`, `podman` (for `mpvc-ai`).


*For package manager setups or troubleshooting tips, consult the **[Prerequisites Guide in docs/README.md](docs/README.md#requirements)**.*

---

## 🛠️ Configuration

Config file located at `~/.config/mpvc/mpvc.conf`.

*For full variable template defaults or configuring backend rules (`mpv.conf` / `yt-dlp.conf`), look over our **[Configuration in docs/README.md](docs/README.md#configuration)**.*

---

## 🗺️ Documentation

Documentation can be found in the repo, man pages, FAQ, README, and dev log:

Repo
: [https://github.com/gmt4/mpvc](https://github.com/gmt4/mpvc)

Manpages
: [https://gmt4.github.io/mpvc/man/man1/](https://gmt4.github.io/mpvc/man/man1/)

Logbook
: [https://gmt4.github.io/mpvc/logbook.html](https://gmt4.github.io/mpvc/logbook.html)

FAQ
: [https://github.com/gmt4/mpvc/docs/FAQ.md](docs/FAQ.md)

## License

- **Core** (`mpvc`): Licensed under the **MIT License**, see [LICENSE.md](LICENSE.md).
- **Extras** (`extras/`): Companion tools as `mpvc-web`, `mpvc-fzf`, `mpvc-tui`, etc. are licensed under **GPLv2+**, see [extras/LICENSE.md](extras/LICENSE.md).

## Issues

If you encounter a bug file an [Issue](../../issues).

