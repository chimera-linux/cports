pkgname = "libsrtp"
pkgver = "2.8.3"
pkgrel = 0
build_style = "meson"
configure_args = ["-Dcrypto-library=openssl"]
hostmakedepends = ["meson", "pkgconf"]
makedepends = ["openssl4-devel"]
pkgdesc = "Library for Secure Real-Time Transport Protocol"
license = "BSD-3-Clause"
url = "https://github.com/cisco/libsrtp"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "dd658603493bfca0c66acee174c9655083a267f56f69d92a9d931300eb21b059"


def post_install(self):
    self.install_license("LICENSE")


@split("devel")
def _(self):
    return self.default_devel()
