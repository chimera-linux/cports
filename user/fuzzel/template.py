pkgname = "fuzzel"
pkgver = "1.15.1"
pkgrel = 0
build_style = "meson"
configure_args = ["-Dsvg-backend=resvg", "-Denable-cairo=disabled"]
hostmakedepends = [
    "meson",
    "pkgconf",
    "scdoc",
]
makedepends = [
    "fcft-devel",
    "fontconfig-devel",
    "freetype-devel",
    "libxkbcommon-devel",
    "linux-headers",
    "pixman-devel",
    "resvg-devel",
    "tllist",
    "wayland-devel",
    "wayland-protocols",
]
pkgdesc = "Application launcher for wlroots-based Wayland compositors"
license = "MIT"
url = "https://codeberg.org/dnkl/fuzzel"
source = f"{url}/archive/{pkgver}.tar.gz"
sha256 = "c3ac956fc8dc1056d3db3a670efa2bbd9cb6be229f43fa3ca64d52f7445072af"
hardening = ["vis", "cfi"]
options = ["etcfiles"]


def post_install(self):
    self.install_license("LICENSE")
