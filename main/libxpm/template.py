pkgname = "libxpm"
pkgver = "3.5.20"
pkgrel = 0
build_style = "gnu_configure"
configure_args = ["--disable-open-zfile"]
hostmakedepends = [
    "automake",
    "gettext",
    "pkgconf",
    "slibtool",
    "xorg-util-macros",
]
makedepends = ["xorgproto", "libsm-devel", "libxext-devel", "libxt-devel"]
pkgdesc = "X PixMap library"
license = "MIT"
url = "https://xorg.freedesktop.org"
source = f"$(XORG_SITE)/lib/libXpm-{pkgver}.tar.gz"
sha256 = "736704d843459abbf769560ff8e443a5de4e6023082e7086c9d195253ada17ff"


def post_install(self):
    self.install_license("COPYING")


@split("devel")
def _(self):
    return self.default_devel()
