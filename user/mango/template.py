pkgname = "mango"
pkgver = "0.19.14"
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
sha256 = "8d6a2ee81c98c7a1db01d9ab13dd972970274d1e4c6f4435377efd60169bc764"
options = ["etcfiles"]


def post_install(self):
    self.uninstall("usr/lib/systemd")
