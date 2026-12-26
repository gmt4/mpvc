# Security Policy

## Supported Versions

Only the latest release is supported, with releases made approximately every year.

| Version     | Supported          |
| ----------- | ------------------ |
| latest      | :white_check_mark: |
| archived    | :x:                |

This approach provides ample time for upgrading ensuring you are always on a supported release.

## Reporting a Vulnerability

If you encounter a security vulnerability please take care to report in a responsible fashion:

1. Keep exploit details out of public mailing lists and issue tracker.

2. Report a security vulnerability via GitHub:

    Navigate to [security](https://github.com/gmt4/mpvc/security) page, use link for *Private vulnerability reporting*.

    For more information see [GitHub documentation](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing-information-about-vulnerabilities/privately-reporting-a-security-vulnerability#privately-reporting-a-security-vulnerability).

3. There is no expected response time. Be prepared to work with volunteers on a solution.

4. Keep in mind participants are volunteering their time, an extensive fix may require fundraising/resources.

## Threat Model (`mpvc-ai`)

`mpvc-ai` controls a local `mpv` instance using a local LLM (`Ollama`) inside an offline Podman pod.

### Scope & Non-Goals
- **In Scope:** Malformed or hallucinated LLM outputs, and indirect prompt injection via untrusted media metadata (e.g., stream titles or tags).
- **Out of Scope:** Interactive debugging via `mpvc-ai shell` (which intentionally mounts `mpvsocket0`), or local privilege escalation by a user who already has host shell access.

### Trust Boundaries & Controls

| Boundary | Control Enforced | Accepted Residual Risk |
| :--- | :--- | :--- |
| **Network** | Pod runs with `--network=none` after `mpvc-ai pull`. | Base Alpine/Ollama images and model weights must be trusted during `pull`. |
| **Container** | Agent runs with `--read-only` rootfs and `:ro` mounts for scripts and `SKILL.md`. | Ephemeral `/tmp` uses in-memory `tmpfs`. |
| **LLM → `mpv` IPC** | Deterministic `jq` schema and allowlist validates verbs, property names, types, and numeric ranges before piping single-line JSON (`jq -c` + `printf`) to `mpvsocket0`. | `mpvsocket0` is mounted into the container; a container breakout or exploit in `curl`/`jq` could bypass the filter and send raw `mpv` IPC commands (such as `run`). |

