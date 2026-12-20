pkgname = "libwps"
pkgver = "0.4.15"
pkgrel = 0
build_style = "gnu_configure"
configure_args = ["--disable-werror"]
make_dir = "."
hostmakedepends = ["pkgconf", "automake", "slibtool"]
makedepends = ["librevenge-devel", "boost-devel"]
pkgdesc = "Library for importing Microsoft Works documents"
license = "MPL-2.0 OR LGPL-2.1-or-later"
url = "https://sourceforge.net/p/libwps/wiki/Home"
source = f"$(SOURCEFORGE_SITE)/libwps/libwps-{pkgver}.tar.xz"
sha256 = "5b29f1ccd5a0f0737d0f8ff49a1f1c01f5988833c028e7882525136c40674ccc"


@split("progs")
def _(self):
    return self.default_progs()


@split("devel")
def _(self):
    return self.default_devel()
