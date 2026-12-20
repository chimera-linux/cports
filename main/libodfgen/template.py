pkgname = "libodfgen"
pkgver = "0.1.9"
pkgrel = 0
build_style = "gnu_configure"
make_dir = "."
hostmakedepends = ["pkgconf", "automake", "slibtool"]
makedepends = ["librevenge-devel", "boost-devel", "libxml2-devel"]
pkgdesc = "ODF generator for librevenge"
license = "MPL-2.0 OR LGPL-2.1-or-later"
url = "https://sourceforge.net/p/libwpd/libodfgen"
source = f"$(SOURCEFORGE_SITE)/libwpd/libodfgen/libodfgen-{pkgver}/libodfgen-{pkgver}.tar.xz"
sha256 = "b68ec10c23b8ac7abed8dfeb181b8592714c1e5bd33997ced0ee8bd6c4612bc5"


@split("devel")
def _(self):
    return self.default_devel()
