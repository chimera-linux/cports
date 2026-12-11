pkgname = "libp11"
pkgver = "0.4.21"
pkgrel = 0
build_style = "gnu_configure"
configure_args = ["--disable-static"]
hostmakedepends = ["automake", "pkgconf", "slibtool"]
makedepends = ["openssl4-devel", "pkcs11-helper-devel"]
pkgdesc = "Library implementing a layer between OpenSSL and PKCS#11"
license = "LGPL-2.1-or-later"
url = "https://github.com/OpenSC/libp11"
source = f"{url}/releases/download/libp11-{pkgver}/libp11-{pkgver}.tar.gz"
sha256 = "efdb523aef8613d447e6a2d38227d4b389866f4bcf4b503130acd7f759490847"
# test suite requires softhsm which is not in repo
options = ["!check"]


@split("devel")
def _(self):
    return self.default_devel()
