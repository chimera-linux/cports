pkgname = "libfreehand"
pkgver = "0.1.4"
pkgrel = 0
build_style = "gnu_configure"
make_dir = "."
hostmakedepends = [
    "automake",
    "gperf",
    "pkgconf",
    "slibtool",
]
makedepends = [
    "boost-devel",
    "icu-devel",
    "lcms2-devel",
    "lcms2-devel",
    "librevenge-devel",
]
pkgdesc = "Parser for Aldus/Macromedia/Adobe FreeHand documents"
license = "MPL-2.0"
url = "https://wiki.documentfoundation.org/DLP/Libraries/libfreehand"
source = f"http://dev-www.libreoffice.org/src/libfreehand/libfreehand-{pkgver}.tar.xz"
sha256 = "350b10d24a76d7e8c8ae98b74c2d432a2c8ddec08935d09856d20b695a35e600"


@split("progs")
def _(self):
    return self.default_progs()


@split("devel")
def _(self):
    return self.default_devel()
