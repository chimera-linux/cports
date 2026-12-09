pkgname = "mangowm"
pkgver = "0.19.13"
pkgrel = 0
build_style = "meson"
configure_args = ["-Dxwayland=enabled"]
hostmakedepends = ["cmake", "meson", "pkgconf", "scdoc"]
makedepends = [
    "cjson-devel",
    "pango-devel",
    "scenefx-devel",
    "wlroots0.20-devel",
]
depends = ["xwayland"]
pkgdesc = "Feature-rich wayland compositor based on dwl"
license = "GPL-3.0-only"
url = "https://github.com/mangowm/mango"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "b6c9fc5a187a7cf25a849c8e8bf18f67546045eab7714ed63ab597bbc8daf29c"
options = ["etcfiles"]
