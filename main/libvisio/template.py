pkgname = "libvisio"
pkgver = "0.1.12"
pkgrel = 0
build_style = "gnu_configure"
make_dir = "."
hostmakedepends = [
    "automake",
    "gperf",
    "perl",
    "pkgconf",
    "slibtool",
]
makedepends = [
    "boost-devel",
    "icu-devel",
    "librevenge-devel",
    "libxml2-devel",
]
pkgdesc = "Library for reading and converting MS Visio diagrams"
license = "MPL-2.0"
url = "https://wiki.documentfoundation.org/DLP/Libraries/libvisio"
source = f"http://dev-www.libreoffice.org/src/libvisio-{pkgver}.tar.xz"
sha256 = "f59fa2e3baf95475256fe84ea0aa1214f43940bae94424f4026b2d633933df01"


@split("progs")
def _(self):
    return self.default_progs()


@split("devel")
def _(self):
    return self.default_devel()
