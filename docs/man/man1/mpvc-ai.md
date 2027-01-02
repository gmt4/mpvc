---
title: mpvc-ai(1)
section: 1
version: v2.0
date: December, 2026
manual: User Commands
layout: default
last_modified_date: 2026-12-28
---

NAME
====

mpvc-ai - Sandboxed offline Podman pod wrapper for controlling mpvc via local Ollama + SKILL.md

SYNOPSIS
========

    usage: mpvc-ai [pull|up|down|status|shell|ask <prompt>] # @version v2.0 (c) gmt4 https://github.com/gmt4/mpvc
      -h|help       : Show this help text
      -a|ask <txt>  : Send prompt to local model
      -q|query <txt>: Ask direct Q&A (reads optional stdin, uses -f skill if set)
      -u|up         : Start offline pod and service
      -d|down       : Stop pod and containers
      -p|pull       : Build image and fetch model
      -s|status     : Check pod and socket state
      -k|kill       : Abort tasks and reset Ollama
      -sh|shell     : Open sandboxed container shell
      -ws|web <addr>: Serve HTTP mpvc-ai requests [127.0.0.1:8765]
    
      -m|model <m>  : Set Ollama model [qwen2.5-coder:3b]
      -S|socket <p> : Set mpv socket [/home/user/.config/mpvc/mpvsocket0]
      -f|file <p>   : Set custom SKILL.md [/home/user/.local/share/mpvc/docs/SKILL.md]
      -w|work <d>   : Set read-only work dir [/home/user/.config/mpvc/ytdl-archive]
      -v|verbose    : Print raw JSON and outputs
    *tips: If unsure where to start, run: mpvc-ai pull && mpvc-ai ask "play lofi"

DESCRIPTION
===========

**mpvc-ai** lets you control a local `mpv` instance using natural language. It runs a local Ollama model inside an air-gapped Podman pod (`--network=none`) alongside a read-only Alpine agent container that reads `SKILL.md`, validates JSON commands against a strict `jq` allowlist, and sends safe `mpv` IPC commands over the host Unix socket via `nc`.

OPTIONS
=======

-a, ask *prompt* : Sends a natural-language request to the local model and runs the resulting safe `mpv` IPC commands (up to 4 reasoning steps).

-d, down : Stops and removes the Podman pod and its containers.

-k, kill : Force-stops active agent containers and restarts the background Ollama container.

-m, model *model* : Sets the Ollama model tag for the current invocation. Defaults to `qwen2.5-coder:3b`.

-p, pull : Builds the local Alpine/`jq` agent container image and downloads the Ollama model into a Podman volume (the only step requiring internet access).

-s, status : Prints the Podman pod state and checks whether the host `mpv` socket exists.

-S, socket *path* : Sets the host `mpv` IPC socket path. Defaults to `$XDG_CONFIG_HOME/mpvc/mpvsocket0` (`~/.config/mpvc/mpvsocket0`).

-sh, shell : Opens an interactive shell inside the read-only sandboxed container.

-u, up : Starts the offline Podman pod and background Ollama service, launching `mpv` on the host socket if needed.

-v, verbose : Prints step timestamps, raw model JSON responses, and command outputs to stderr.

-h, help : Prints the usage summary and exits.

EXAMPLES
========

Download the model and build the local container image:

    $ mpvc-ai pull

Send a natural-language playback request with verbose agent output:

    $ mpvc-ai -v ask "play some lofi tracks and set volume to 40"

Query using a custom Ollama model and socket:

    $ mpvc-ai -m qwen2.5-coder:7b -S /tmp/mpvsocket ask "skip to next track"

ENVIRONMENT
===========

- `MPVC_CONFIG_DIR`: Base configuration directory for `mpvc`. Defaults to `$XDG_CONFIG_HOME/mpvc` (`~/.config/mpvc`).
- `MPVC_SOCKET`: Path to the host `mpv` IPC socket mounted into the container. Defaults to `$MPVC_CONFIG_DIR/mpvsocket0`.
- `MPVC_SKILL`: Custom path to the `SKILL.md` prompt file. Defaults to `$XDG_DATA_HOME/mpvc/docs/SKILL.md`.
- `MPVC_AI_MODEL`: Ollama model tag to pull and query. Defaults to `qwen2.5-coder:3b`.
- `MPVC_AI_KEEP_ALIVE`: Duration Ollama keeps the model loaded in memory between requests. Defaults to `1h`.
- `MPVC_AI_POD`: Name of the offline Podman pod. Defaults to `mpvc-ai`.
- `MPVC_AI_VOL`: Name of the Podman volume storing pulled Ollama models. Defaults to `mpvc-ollama-models`.
- `MPVC_AI_OLLAMA_HOST`: Host address for Ollama API requests inside the pod. Defaults to `127.0.0.1`.
- `MPVC_AI_OLLAMA_PORT`: Port for Ollama API requests inside the pod. Defaults to `11434`.
- `MPVC_AI_OLLAMA_IMG`: Container image used for the Ollama service. Defaults to `docker.io/ollama/ollama:latest`.
- `MPVC_AI_AGENT_IMG`: Local container image tag built for the sandboxed agent. Defaults to `localhost/mpvc-agent:latest`.
- `MPVC_AI_VERBOSE`: Set to `1` to print raw model JSON responses and command outputs to stderr. Defaults to `0`.

FILES
=====

- `~/.config/mpvc/mpvsocket0`: Default `mpv` IPC socket mounted into the agent container at `/tmp/mpvsocket0`.
- `~/.config/mpvc/ytdl-archive`: Local media archive directory mounted read-only into the agent container for `find_archive` and `play_archive` lookups.
- `~/.local/share/mpvc/docs/SKILL.md`: Instruction file mounted read-only into `/workspace/SKILL.md` to guide model command selection.

SEE ALSO
========

[mpvc(1)](mpvc.html),
[mpvc(5)](mpvc.conf.html),
[mpvc-fzf(1)](mpvc-fzf.html),
[mpvc-tui(1)](mpvc-tui.html),
[mpvc-web(1)](mpvc-web.html),
[mpvc-index](.),

AUTHOR
======

Manual written by gmt4. See <https://github.com/gmt4/mpvc> for more information.

REPORTING BUGS
==============

Report bugs at: <https://github.com/gmt4/mpvc/issues>

