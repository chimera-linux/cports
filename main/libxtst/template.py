pkgname = "libxtst"
pkgver = "1.2.6"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepends = [
    "automake",
    "libtool",
    "pkgconf",
    "xorg-util-macros",
]
makedepends = [
    "libxext-devel",
    "libxi-devel",
    "xorgproto",
]
pkgdesc = "X Tst library"
license = "MIT"
url = "https://xorg.freedesktop.org"
source = f"$(XORG_SITE)/lib/libXtst-{pkgver}.tar.xz"
sha256 = "f94f0b37c07d80d877f3eda2c2405cc7e62aa9842f6310354aa349e3d66a4fe5"


def post_install(self):
    self.install_license("COPYING")


@split("devel")
def _(self):
    return self.default_devel()
