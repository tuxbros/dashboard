#!/bin/sh
# Install or remove Dashboard under ~/.local (no sudo).
# Override the destination with PREFIX=/some/path ./install.sh
#
# Copyright (c) 2026 Gymbor & Tux Boss
# SPDX-License-Identifier: MIT

set -e
ROOT=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
PREFIX="${PREFIX:-$HOME/.local}"
SLUG="dashboard"
DOMAIN="dashboard"

BIN="$PREFIX/bin/$SLUG"
DESKTOP="$PREFIX/share/applications/$SLUG.desktop"
ICON="$PREFIX/share/icons/hicolor/scalable/apps/$SLUG.svg"
MO="$PREFIX/share/locale/sk/LC_MESSAGES/$DOMAIN.mo"

install_app() {
    mkdir -p "$PREFIX/bin" \
             "$PREFIX/share/applications" \
             "$PREFIX/share/icons/hicolor/scalable/apps"

    install -m755 "$ROOT/src/$SLUG" "$BIN"
    install -m644 "$ROOT/data/$SLUG.desktop" "$DESKTOP"
    install -m644 "$ROOT/data/$SLUG.svg" "$ICON"

    python3 "$ROOT/po/compile" --destdir "$PREFIX/share/locale"

    # Desktop Exec= expects the binary to be on PATH.
    if command -v update-desktop-database >/dev/null 2>&1; then
        update-desktop-database "$PREFIX/share/applications" 2>/dev/null || true
    fi
    if command -v gtk-update-icon-cache >/dev/null 2>&1; then
        gtk-update-icon-cache -f -t "$PREFIX/share/icons/hicolor" 2>/dev/null || true
    fi

    echo "Installed $SLUG to $PREFIX"
    echo "  $BIN"
    echo "  $DESKTOP"
    echo "If the menu does not show it yet, log out and back in."
    echo "Open it from the menu, or bind Super+D only if that key is still free:"
    echo "  xfconf-query -c xfce4-keyboard-shortcuts -p '/commands/custom/<Super>d' >/dev/null 2>&1 || xfconf-query -c xfce4-keyboard-shortcuts -n -t string -p '/commands/custom/<Super>d' -s \"$BIN\""
}

uninstall_app() {
    rm -f "$BIN" "$DESKTOP" "$ICON" "$MO"
    rmdir "$PREFIX/share/locale/sk/LC_MESSAGES" 2>/dev/null || true
    rmdir "$PREFIX/share/locale/sk" 2>/dev/null || true
    if command -v update-desktop-database >/dev/null 2>&1; then
        update-desktop-database "$PREFIX/share/applications" 2>/dev/null || true
    fi
    if command -v gtk-update-icon-cache >/dev/null 2>&1; then
        gtk-update-icon-cache -f -t "$PREFIX/share/icons/hicolor" 2>/dev/null || true
    fi
    echo "Removed $SLUG from $PREFIX"
}

usage() {
    echo "Usage: $0 [install|uninstall]"
    echo "Installs to PREFIX (default: \$HOME/.local). No sudo needed."
}

case "${1:-install}" in
    install)    install_app ;;
    uninstall)  uninstall_app ;;
    -h|--help)  usage ;;
    *)
        usage >&2
        exit 1
        ;;
esac
