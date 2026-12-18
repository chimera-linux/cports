pkgname = "dialog"
pkgver = "1.3.20260721"
pkgrel = 0
build_style = "gnu_configure"
configure_args = ["--with-ncursesw", "--disable-nls"]
# broken to reconf
configure_gen = []
makedepends = ["ncurses-devel"]
pkgdesc = "Tool to display dialog boxes from shell scripts"
license = "LGPL-2.1-only"
url = "https://invisible-island.net/dialog"
source = f"https://invisible-mirror.net/archives/dialog/dialog-{pkgver.replace('.2026', '-2026')}.tgz"
sha256 = "62bdf59057d4f760a1cc2217827f07887b4a3eebf694c25eacd4803d2171cdc6"
hardening = ["vis", "cfi"]


def post_install(self):
    self.uninstall("usr/lib")
