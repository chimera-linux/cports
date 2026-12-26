pkgname = "libscfg"
pkgver = "0.2.0"
pkgrel = 0
build_style = "meson"
hostmakedepends = [
    "meson",
    "pkgconf",
]
pkgdesc = "C implementation of the scfg config format"
license = "MIT"
url = "https://codeberg.org/emersion/libscfg"
source = f"{url}/releases/download/v{pkgver}/libscfg-{pkgver}.tar.gz"
sha256 = "18bf24666aa77b12347b6dffeec32b2e7d24719698041c372ab27da80d16150c"


def post_install(self):
    self.install_license("LICENSE")


@split("devel")
def _(self):
    return self.default_devel()
