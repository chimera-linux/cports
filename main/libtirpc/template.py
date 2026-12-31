pkgname = "libtirpc"
pkgver = "1.3.8"
pkgrel = 1
build_style = "gnu_configure"
configure_args = ["--enable-rpcdb"]
hostmakedepends = [
    "automake",
    "libtool",
    "pkgconf",
]
makedepends = [
    "heimdal-devel",
    "linux-headers",
    "musl-bsd-headers",
]
pkgdesc = "Transport Independent RPC library"
license = "BSD-3-Clause"
url = "https://sourceforge.net/projects/libtirpc"
source = f"$(SOURCEFORGE_SITE)/libtirpc/libtirpc-{pkgver}.tar.bz2"
sha256 = "8839959bfcc7a0f4c609d8e4f53f1c67ae33de23775ec35beb39ff15adf11920"
options = ["etcfiles", "linkundefver"]


def post_install(self):
    self.install_license("COPYING")


@split("devel")
def _(self):
    return self.default_devel()
