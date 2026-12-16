pkgname = "vipsdisp"
pkgver = "4.2.1"
pkgrel = 0
build_style = "meson"
hostmakedepends = ["meson", "ninja", "pkgconf"]
makedepends = ["libvips-devel", "gtk4-devel"]
pkgdesc = "Libvips based image viewer"
license = "MIT"
url = "https://github.com/libvips/vipsdisp"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "8248cbca97b8999c1b34af9792a9c729610ae1820df78942e5a3e36b40975528"
# broken
hardening = ["vis", "!cfi"]
# libvips cross broken
options = ["!cross"]


def post_install(self):
    self.install_license("LICENCE.txt")
