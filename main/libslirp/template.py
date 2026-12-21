pkgname = "libslirp"
pkgver = "4.9.8"
pkgrel = 0
build_style = "meson"
hostmakedepends = ["meson", "pkgconf"]
makedepends = ["glib-devel", "linux-headers"]
pkgdesc = "General purpose TCP-IP emulator"
license = "BSD-3-Clause"
url = "https://gitlab.freedesktop.org/slirp/libslirp"
source = f"{url}/-/archive/v{pkgver}/libslirp-v{pkgver}.tar.gz"
sha256 = "8e6419aba575d9b35a188ae3c1f2c4ba5140469100823561122bd890e5b94bae"
options = ["linkundefver"]


def post_install(self):
    self.install_license("COPYRIGHT")


@split("devel")
def _(self):
    return self.default_devel()
