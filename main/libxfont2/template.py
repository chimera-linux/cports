pkgname = "libxfont2"
pkgver = "2.0.10"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepends = [
    "automake",
    "libtool",
    "pkgconf",
    "xorg-util-macros",
]
makedepends = [
    "freetype-devel",
    "libfontenc-devel",
    "xorgproto",
    "xtrans",
]
pkgdesc = "X font 2 library"
license = "MIT"
url = "https://xorg.freedesktop.org"
source = f"$(XORG_SITE)/lib/libXfont2-{pkgver}.tar.xz"
sha256 = "cef1f4ad9cd69f439bb1ac484bdc8f9d7f8e70215b92d8ca86b96e31513e5f9c"
# FIXME int (e.g. xorg fails check)
hardening = ["!int"]


def post_install(self):
    self.install_license("COPYING")


@split("devel")
def _(self):
    return self.default_devel()
