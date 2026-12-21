Name:           mpvc
Version:        %{?_version}%{!?_version:2.0}
Release:        1%{?dist}
Summary:        Lightweight CLI and web controller for the mpv media player
License:        MIT AND GPL-2.0-or-later
URL:            https://github.com/gmt4/mpvc
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildArch:      noarch
Requires:       mpv
Requires:       socat
Recommends:     curl
Recommends:     fzf
Recommends:     jq
Recommends:     mpv-mpris
Recommends:     python3
Recommends:     yt-dlp
Suggests:       avahi-tools
Suggests:       ffmpeg-free
Suggests:       ImageMagick
Suggests:       openssl
Suggests:       qrencode

%description
mpvc is a lightweight, POSIX-compliant shell script controller for the mpv
media player using Unix sockets.

In addition to core command-line queue and playback controls, this package
includes companion tools for interactive fuzzy-finder playlist management,
a terminal user interface with notifications, and a browser-based remote
interface.

%prep
%autosetup -n %{name}-%{version}
cp -p extras/LICENSE.md LICENSE-extras.md

%build
# Pure POSIX shell scripts; no compilation required.

%install
install -Dpm 0755 mpvc %{buildroot}%{_bindir}/mpvc
install -Dpm 0755 extras/mpvc-* -t %{buildroot}%{_bindir}/

install -d %{buildroot}%{_mandir}/man1
install -pm 0644 docs/man/man1/*.1 %{buildroot}%{_mandir}/man1/

%files
%license LICENSE.md LICENSE-extras.md
%doc README.md
%{_bindir}/mpvc
%{_bindir}/mpvc-*
%{_mandir}/man1/*.1*

%changelog
* Wed Dec 09 2026 gmt4 <gmt4@github.com> - %{version}-1
- Initial RPM package release
