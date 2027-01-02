---
title: mpvc-voice(1)
section: 1
version: v2.0
date: January, 2027
manual: User Commands
layout: default
last_modified_date: 2027-01-02
---

NAME
====

mpvc-voice - Portable Linux/BSD offline voice daemon for mpvc and mpvc-ai

SYNOPSIS
========

    mpvc-voice [-l <lang>] [-w <wake>] [setup|start|stop|status] # @version v2.0 (c) gmt4 https://github.com/gmt4/mpvc
      -h|help      : Show help text
      -l|lang <c>  : Set voice language (es/en) [en]
      -w|wake <w>  : Set wake word [music]
      -a|ai        : Enable AI fallback via mpvc-ai
      -s|setup     : Install venv and speech model
      -u|start     : Start background voice daemon
      -u|stop      : Stop background voice daemon
      -t|test      : Run listener in foreground (Ctrl+C to stop)
      -g|logs      : Follow background daemon logs
    *tips: Run: mpvc-voice setup && mpvc-voice start

DESCRIPTION
===========

mpvc-voice runs an offline speech recognizer built on Vosk and POSIX shell
tools to trigger mpvc playback commands and optional mpvc-ai queries on Linux
and BSD systems.

OPTIONS
=======

-a, --ai
: Forward unrecognized spoken commands to mpvc-ai ask and speak replies via espeak-ng or espeak.

-l, --lang code
: Choose the active speech model and command dictionary (en or es). Defaults to en.

-w, --wake word
: Override the trigger prefix spoken before each command. Defaults to music (musica for es).

setup
: Create the local Python virtual environment and fetch the selected Vosk speech model.

start, stop, status
: Manage the background voice listener daemon and its PID file.

test, logs
: Run the listener interactively in the foreground or follow daemon log output.

EXAMPLES
========

Download the speech model and test voice commands interactively:

    $ mpvc-voice setup && mpvc-voice test

Run in Spanish with AI fallback enabled in the background:

    $ mpvc-voice -l es -a start

ENVIRONMENT
===========

* `MPVC_VOICE_LANG`
  Default speech recognition language (en or es).

* `MPVC_VOICE_WAKE`
  Default wake word prefix (music or musica).

* `MPVC_VOICE_AI`
  Set to 1 to enable mpvc-ai fallback by default.

FILES
=====

~/.local/share/mpvc/voice/
: Stores the Python virtual environment and extracted Vosk models.

/tmp/mpvc-voice.pid, /tmp/mpvc-voice.log
: Default runtime PID and log files for the background daemon.

SEE ALSO
========

mpv(1),
[mpvc(1)](mpvc.html),
[mpvc-ai(1)](mpvc-ai.html),
[mpvc-fzf(1)](mpvc-fzf.html),
[mpvc-index](.),

AUTHOR
======

Manual written by gmt4. See <https://github.com/gmt4/mpvc> for more information.

REPORTING BUGS
==============

Report bugs at: <https://github.com/gmt4/mpvc/issues>
