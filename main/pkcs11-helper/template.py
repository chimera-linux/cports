pkgname = "pkcs11-helper"
pkgver = "1.31.0"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--enable-slotevent",
    "--enable-threading",
]
hostmakedepends = ["automake", "pkgconf", "libtool"]
makedepends = ["openssl4-devel"]
pkgdesc = "Helper library for multiple PKCS#11 providers"
license = "GPL-2.0-only AND BSD-3-Clause"
url = "https://github.com/OpenSC/pkcs11-helper"
source = f"{url}/archive/refs/tags/pkcs11-helper-{pkgver}.tar.gz"
sha256 = "585e0347892bdf45220b080c9eae9216b461f96369c19be1e4bb6d80a078dc6b"
# vis breaks symbols
hardening = ["!vis"]


def post_install(self):
    self.install_license("COPYING")
    self.install_license("COPYING.BSD")


@split("devel")
def _(self):
    return self.default_devel()
