pkgname = "libxi"
pkgver = "1.8.4"
pkgrel = 0
build_style = "gnu_configure"
configure_args = ["--enable-malloc0returnsnull"]
hostmakedepends = [
    "automake",
    "libtool",
    "pkgconf",
    "xmlto",
    "xorg-util-macros",
]
makedepends = ["xorgproto", "libxfixes-devel", "libxext-devel"]
pkgdesc = "X Input extension library"
license = "MIT"
url = "https://xorg.freedesktop.org"
source = f"$(XORG_SITE)/lib/libXi-{pkgver}.tar.xz"
sha256 = "ddd6057b89a91903bc2f884d55c8467440906945e482c36547260dff28661afc"


def post_install(self):
    self.install_license("COPYING")


@split("devel")
def _(self):
    return self.default_devel()
