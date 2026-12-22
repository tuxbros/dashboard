#!/usr/bin/env bash
# Build brodash_<ver>_all.deb with dpkg-deb (no debhelper needed).
# Copyright (c) 2026 Tux Bros
set -euo pipefail
cd "$(dirname "$0")"
VER=1.1.0
PKG=brodash
R=build/${PKG}_${VER}_all
rm -rf build
mkdir -p "$R/DEBIAN" "$R/usr/bin" "$R/usr/share/applications" \
  "$R/usr/share/icons/hicolor/scalable/apps" \
  "$R/usr/share/locale" \
  "$R/usr/share/doc/$PKG"

install -m755 src/dashboard "$R/usr/bin/brodash"
ln -s brodash "$R/usr/bin/dashboard"
install -m644 data/dashboard.desktop "$R/usr/share/applications/brodash.desktop"
install -m644 data/dashboard.svg "$R/usr/share/icons/hicolor/scalable/apps/brodash.svg"
ln -s brodash.svg "$R/usr/share/icons/hicolor/scalable/apps/dashboard.svg"
python3 po/compile --destdir "$R/usr/share/locale"
python3 po/compile >/dev/null
install -m644 README.md "$R/usr/share/doc/$PKG/"
install -m644 debian/copyright "$R/usr/share/doc/$PKG/copyright"
gzip -9n -c debian/changelog > "$R/usr/share/doc/$PKG/changelog.gz"
mkdir -p "$R/usr/share/man/man1"
gzip -9n -c debian/brodash.1 > "$R/usr/share/man/man1/brodash.1.gz"
ln -s brodash.1.gz "$R/usr/share/man/man1/dashboard.1.gz"
install -m755 debian/postinst debian/postrm "$R/DEBIAN/"

SIZE=$(du -sk --exclude=DEBIAN "$R" | cut -f1)
sed "s/^Installed-Size: .*/Installed-Size: $SIZE/" debian/control > "$R/DEBIAN/control"
chmod 644 "$R/DEBIAN/control"
(cd "$R" && find usr -type f -exec md5sum {} + > DEBIAN/md5sums)
find "$R" -name __pycache__ -prune -exec rm -rf {} +
dpkg-deb --root-owner-group -Zxz --build "$R" "../${PKG}_${VER}_all.deb"
