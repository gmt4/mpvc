Name:           mpvc
Version:        %{?_version}%{!?_version:2.0}
Release:        1%{?dist}
Summary:        An mpc-like CLI and web controller for mpv
License:        MIT AND GPL-2.0-or-later
URL:            https://github.com/gmt4/mpvc
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildArch:      noarch
Requires:       mpv
Requires:       socat
Recommends:     fzf
Recommends:     mpv-mpris
Recommends:     yt-dlp

%description
mpvc is a lightweight, POSIX-compliant shell script controller for the mpv
media player using Unix sockets.

In addition to core command-line queue and playback controls, this package
includes companion tools for interactive fzf playlist management (mpvc-fzf),
a terminal user interface with notifications (mpvc-tui), and a browser-based
remote interface (mpvc-web).

%prep
%autosetup -n %{name}-%{version}

%build
# Pure POSIX shell scripts; no compilation required.

%install
install -Dpm 0755 mpvc %{buildroot}%{_bindir}/mpvc
install -Dpm 0755 extras/mpvc-fzf %{buildroot}%{_bindir}/mpvc-fzf
install -Dpm 0755 extras/mpvc-tui %{buildroot}%{_bindir}/mpvc-tui
install -Dpm 0755 extras/mpvc-web %{buildroot}%{_bindir}/mpvc-web
install -Dpm 0755 extras/mpvc-web-browser %{buildroot}%{_bindir}/mpvc-web-browser
install -Dpm 0755 extras/mpvc-web-video %{buildroot}%{_bindir}/mpvc-web-video
install -Dpm 0755 extras/mpvc-cut %{buildroot}%{_bindir}/mpvc-cut
install -Dpm 0755 extras/mpvc-mpris %{buildroot}%{_bindir}/mpvc-mpris
install -Dpm 0755 extras/mpvc-chapter %{buildroot}%{_bindir}/mpvc-chapter
install -Dpm 0755 extras/mpvc-autopilot %{buildroot}%{_bindir}/mpvc-autopilot
install -Dpm 0755 extras/mpvc-equalizer %{buildroot}%{_bindir}/mpvc-equalizer

install -d %{buildroot}%{_mandir}/man1
install -pm 0644 docs/man/man1/*.1 %{buildroot}%{_mandir}/man1/

%files
%license LICENSE.md extras/LICENSE.md
%doc README.md docs/README.md docs/FAQ.md
%{_bindir}/mpvc
%{_bindir}/mpvc-fzf
%{_bindir}/mpvc-tui
%{_bindir}/mpvc-web
%{_bindir}/mpvc-web-browser
%{_bindir}/mpvc-web-video
%{_bindir}/mpvc-cut
%{_bindir}/mpvc-mpris
%{_bindir}/mpvc-chapter
%{_bindir}/mpvc-autopilot
%{_bindir}/mpvc-equalizer
%{_mandir}/man1/*.1*

%changelog
* Wed Dec 09 2026 gmt4 <gmt4@github.com> - 2.0-1
- Initial RPM package release
