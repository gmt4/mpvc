# Packaging & Native Package Installs

This directory contains package definitions for `mpvc` across major Linux distributions and macOS. Power users can use these files to install `mpvc` cleanly through their system package manager without manually cloning the repository, while maintainers can use them as templates for downstream repositories.

## Directory Contents

* `flake.nix` — Self-contained Nix flake (bundles runtime dependencies and `m`/`mx` symlinks)
* `mpvc.rb` — Homebrew formula pulling directly from `master`
* `PKGBUILD` — Arch Linux VCS package (`mpvc-gmt4-git`) for `makepkg` and the AUR
* `mpvc.spec` — RPM spec file for Fedora, RHEL, and openSUSE (supports dynamic `_version`)
* `debian/` — Debian and Ubuntu package metadata (`control`, `rules`, `changelog`)

---

## 1. Direct Install Without Cloning (Power Users)

### Nix Flakes
Run or install directly from GitHub without cloning:

```sh
# Run directly without installing
nix run "github:gmt4/mpvc?dir=docs/packaging" -- -v

# Install into your user profile
nix profile install "github:gmt4/mpvc?dir=docs/packaging"
```

### Homebrew (macOS & Linuxbrew)
Download the formula and install from source:

```sh
curl -fsSL https://github.com/gmt4/mpvc/raw/refs/heads/master/docs/packaging/mpvc.rb -o /tmp/mpvc.rb
brew install --build-from-source /tmp/mpvc.rb
```

### Arch Linux (`makepkg`)
Fetch only the `PKGBUILD` into a temporary directory and build `mpvc-gmt4-git`:

```sh
mkdir -p /tmp/mpvc-pkg && cd /tmp/mpvc-pkg
curl -fsSLO https://github.com/gmt4/mpvc/raw/refs/heads/master/docs/packaging/PKGBUILD
makepkg -si
```

### Fedora / RHEL / openSUSE (`rpmbuild`)
Download only `mpvc.spec`, fetch the upstream tarball with `spectool`, and build the RPM:

```sh
rpmdev-setuptree
curl -fsSL https://github.com/gmt4/mpvc/raw/refs/heads/master/docs/packaging/mpvc.spec -o ~/rpmbuild/SPECS/mpvc.spec
spectool -g -R ~/rpmbuild/SPECS/mpvc.spec
rpmbuild -ba ~/rpmbuild/SPECS/mpvc.spec
```
*Note: If a version tag is not published yet, override `_version` to build from a specific tag or commit, e.g. `rpmbuild -ba --define "_version 2.0" ~/rpmbuild/SPECS/mpvc.spec`.*

---

## 2. Local Builds from a Cloned Repo (Maintainers & Developers)

Run the following commands from the **repository root** unless noted otherwise.

### Nix (`flake.nix`)
```sh
nix build ./docs/packaging
```

### Homebrew (`mpvc.rb`)
```sh
brew install --build-from-source ./docs/packaging/mpvc.rb
brew audit --strict ./docs/packaging/mpvc.rb
```

### Arch Linux (`PKGBUILD`)
```sh
cd docs/packaging
makepkg -si
makepkg --printsrcinfo > .SRCINFO
```

### RPM-based Distributions (`mpvc.spec`)
```sh
rpmdev-setuptree
git archive --format=tar.gz --prefix=mpvc-2.0/ HEAD > ~/rpmbuild/SOURCES/mpvc-2.0.tar.gz
rpmbuild -ba docs/packaging/mpvc.spec
```

### Debian / Ubuntu (`debian/`)
```sh
cp -r docs/packaging/debian .
dpkg-buildpackage -us -uc -b
```
*Note: Remove the copied `debian/` directory from the repository root after building.*

---

## 3. Maintainer Notes

* **Dependencies:** Core runtime dependencies are `sh`, `mpv`, and `socat`. Optional/recommended dependencies used by companion tools (`mpvc-fzf`, `mpvc-tui`, `mpvc-web`) are `fzf`, `yt-dlp`, `mpv-mpris`, `jq`, `curl`, `awk`, and `python`.
* **Installed Files:** Packages install `mpvc` and `extras/mpvc-*` to `$PREFIX/bin`, man pages from `docs/man/man1/*.1` to `$PREFIX/share/man/man1`, and license/documentation files to `$PREFIX/share/doc/mpvc` and `$PREFIX/share/licenses/mpvc`.
* **Version Sync:** Update `version` / `pkgver` across `flake.nix`, `mpvc.rb`, `PKGBUILD`, `mpvc.spec`, and `debian/changelog` when tagging a new release.

