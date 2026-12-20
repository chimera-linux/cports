pkgname = "libpagemaker"
pkgver = "0.0.5"
pkgrel = 0
build_style = "gnu_configure"
make_dir = "."
hostmakedepends = ["pkgconf", "automake", "slibtool"]
makedepends = ["librevenge-devel", "boost-devel"]
pkgdesc = "Library for Aldus/Adobe PageMaker format"
license = "MPL-2.0"
url = "https://wiki.documentfoundation.org/DLP/Libraries/libpagemaker"
source = f"https://dev-www.libreoffice.org/src/libpagemaker/libpagemaker-{pkgver}.tar.xz"
sha256 = "6411553abd9fc717a2ef3c62ac2e44b53eb3de59d2e86cd76fe1fea1185e7d84"


@split("progs")
def _(self):
    return self.default_progs()


@split("devel")
def _(self):
    return self.default_devel()
