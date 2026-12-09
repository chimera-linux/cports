pkgname = "libxaw"
pkgver = "1.0.16"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepends = ["automake", "pkgconf", "slibtool", "xorg-util-macros"]
makedepends = [
    "libxext-devel",
    "libxmu-devel",
    "libxpm-devel",
    "libxt-devel",
    "xorgproto",
]
pkgdesc = "X Athena Widgets library"
license = "MIT"
url = "https://xorg.freedesktop.org"
source = f"$(XORG_SITE)/lib/libXaw-{pkgver}.tar.xz"
sha256 = "731d572b54c708f81e197a6afa8016918e2e06dfd3025e066ca642a5b8c39c8f"


def post_install(self):
    self.install_license("COPYING")


@split("devel")
def _(self):
    return self.default_devel()
