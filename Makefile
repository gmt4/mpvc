#
# @file Makefile
# @description POSIX Makefile wrapper delegating installation to mpvc-installer
# @author gmt4 <gmt4 at github.com> (c) Copyright 2022 GPLv2+
# @url https://github.com/gmt4/mpvc/
# SPDX-License-Identifier: GPL-2.0-or-later
#

PREFIX ?= /usr/local
BINDIR ?= $(DESTDIR)$(PREFIX)/bin
MANDIR ?= $(DESTDIR)$(PREFIX)/share/man/man1
DOCDIR ?= $(DESTDIR)$(PREFIX)/share/doc/mpvc
LICDIR ?= $(DESTDIR)$(PREFIX)/share/licenses/mpvc
INSTALLER := ./extras/mpvc-installer

all:
	@echo "Nothing to build; run 'make install'"

install:
	BINDIR="$(BINDIR)" $(INSTALLER) install
	MANDIR="$(MANDIR)" $(INSTALLER) man
	DOCDIR="$(DOCDIR)" $(INSTALLER) docs
	LICDIR="$(LICDIR)" $(INSTALLER) licenses

uninstall:
	BINDIR="$(BINDIR)" $(INSTALLER) uninstall
	rm -rf "$(DOCDIR)" "$(LICDIR)"
	rm -f "$(MANDIR)/mpvc"*.1

check:
	$(INSTALLER) lint

.PHONY: all install uninstall check
