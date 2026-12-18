pkgname = "xwd"
pkgver = "1.0.10"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepends = ["pkgconf", "automake", "libtool", "xorg-util-macros"]
makedepends = ["libx11-devel", "libxkbfile-devel"]
pkgdesc = "Dump an image of an X window"
license = "MIT"
url = "https://xorg.freedesktop.org"
source = f"$(XORG_SITE)/app/xwd-{pkgver}.tar.gz"
sha256 = "27c8f5cf7e3c76badfd5e93c57c347138d9e9e0d63ee7b31c845e7a62aaf45d4"
hardening = ["vis", "!cfi"]


def post_install(self):
    self.install_license("COPYING")
