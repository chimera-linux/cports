pkgname = "libfontenc"
pkgver = "1.1.10"
pkgrel = 0
build_style = "gnu_configure"
configure_args = ["--with-encodingsdir=/usr/share/fonts/encodings"]
# cycle with mkfontscale
configure_gen = []
hostmakedepends = ["pkgconf"]
makedepends = ["xorgproto", "zlib-ng-compat-devel"]
pkgdesc = "Fontenc Library from X.org"
license = "MIT"
url = "https://xorg.freedesktop.org"
source = f"$(XORG_SITE)/lib/libfontenc-{pkgver}.tar.xz"
sha256 = "daa186a49e3cc2b6fc585ca09971351e6f010f618abc6a164eda82e42e4aa4d6"


def post_install(self):
    self.install_license("COPYING")


@split("devel")
def _(self):
    return self.default_devel()
