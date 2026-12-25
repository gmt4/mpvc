---
title: mpvc-ai(1)
section: 1
version: v2.0
date: December, 2026
manual: User Commands
layout: default
last_modified_date: 2026-12-25
---

# NAME

mpvc-ai -- Offline Podman wrapper for controlling mpvc with a local LLM

# SYNOPSIS

**mpvc-ai** [*command*] [*prompt*]

# DESCRIPTION

**mpvc-ai** lets you control a local `mpv` instance using natural language. It runs a local Ollama model inside an air-gapped Podman pod (`--network=none`) alongside a read-only Alpine agent container that reads `SKILL.md` and executes only allowlisted `mpvc` subcommands over the host Unix socket.

# COMMANDS

- **pull**: Builds the local agent container image and downloads the Ollama model into a Podman volume (the only step requiring internet access).
- **up**: Starts the offline Podman pod and background Ollama service, launching `mpv` on the host socket if needed.
- **down**: Stops and removes the Podman pod and its containers.
- **status**: Prints the Podman pod state and checks whether the host `mpv` socket exists.
- **shell**: Opens an interactive shell inside the read-only sandboxed container.
- **ask** *prompt*: Sends a natural-language request to the local model and runs the resulting safe `mpvc` commands (up to 4 reasoning steps).
- **-h, --help, help**: Prints the usage summary and exits.

# ENVIRONMENT

- **MPVC_AI_MODEL**: Ollama model tag to pull and query. Defaults to `qwen2.5-coder:3b`.
- **MPVC_AI_VERBOSE**: Set to `1` to print raw model JSON responses and full command outputs to stderr during `ask`. Defaults to `0`.
- **QUIETFLAG**: Controls `mpvc` output verbosity inside the agent container (`1` for quiet, `0` for normal output). Defaults to `1`.
- **MPVC_SOCKET**: Path to the host `mpv` IPC socket mounted into the container. Defaults to `$XDG_CONFIG_HOME/mpvc/mpvsocket0` (`~/.config/mpvc/mpvsocket0`).
- **MPVC_SKILL**: Custom path to the `SKILL.md` prompt file. Auto-detected from `$REPO_DIR/SKILL.md` or `$REPO_DIR/docs/SKILL.md` if unset.
- **MPVC_AI_KEEP_ALIVE**: Duration Ollama keeps the model loaded in memory between requests. Defaults to `30m`.
- **MPVC_AI_POD**: Name of the offline Podman pod. Defaults to `mpvc-ai`.
- **MPVC_AI_VOL**: Name of the Podman volume storing pulled Ollama models. Defaults to `mpvc-ollama-models`.

# EXAMPLES

Download the model and build the local container image:

    $ mpvc-ai pull

Send a natural-language playback request with verbose agent output:

    $ MPVC_AI_VERBOSE=1 mpvc-ai ask "play some lofi and set volume to 40"

# FILES

- `~/.config/mpvc/mpvsocket0`: Default `mpv` IPC socket mounted into the agent container.
- `SKILL.md`: Instruction file mounted read-only into `/workspace/SKILL.md` to guide model command selection.

# SEE ALSO

mpv(1), mpvc(1), mpvc-fzf(1), mpvc-tui(1), mpvc-web(1)

# AUTHOR

Manual written by gmt4. See the [mpvc repository](https://github.com/gmt4/mpvc "gmt4/mpvc GitHub repository") for more information.

# REPORTING BUGS

Report bugs on the [mpvc issue tracker](https://github.com/gmt4/mpvc "gmt4/mpvc GitHub issues").

