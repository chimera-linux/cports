pkgname = "mango"
pkgver = "0.19.10"
pkgrel = 0
build_style = "meson"
hostmakedepends = [
    "meson",
    "pkgconf",
    "wayland-progs",
]
makedepends = [
    "cairo-devel",
    "cjson-devel",
    "libdrm-devel",
    "libglvnd-devel",
    "libinput-devel",
    "libxcb-devel",
    "libxkbcommon-devel",
    "pango-devel",
    "pcre2-devel",
    "pixman-devel",
    "scenefx-devel",
    "wayland-devel",
    "wayland-protocols",
    "wlroots0.20-devel",
    "xcb-util-wm-devel",
]
depends = ["xwayland"]
pkgdesc = "Lightweight and feature-rich Wayland compositor"
license = "GPL-3.0-or-later"
url = "https://github.com/mangowm/mango"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "a6b3956b0571118d1352ad1a0fab34dbf4fb5dd738e900451c1a9e2a39a0c18a"
options = ["etcfiles"]


def post_install(self):
    self.uninstall("usr/lib/systemd")
