pkgname = "libmspub"
pkgver = "0.1.6"
pkgrel = 0
build_style = "gnu_configure"
make_dir = "."
hostmakedepends = [
    "automake",
    "pkgconf",
    "slibtool",
]
makedepends = [
    "boost-devel",
    "icu-devel",
    "librevenge-devel",
    "zlib-ng-compat-devel",
]
pkgdesc = "Library for mspub format"
license = "MPL-2.0"
url = "https://wiki.documentfoundation.org/DLP/Libraries/libmspub"
source = (
    f"https://dev-www.libreoffice.org/src/libmspub/libmspub-{pkgver}.tar.xz"
)
sha256 = "408eb742b172a0ccbd128a0ff6402eee495839cd905198ce2b3f2607bba617f4"
tool_flags = {"CXXFLAGS": ["-D_HAS_AUTO_PTR_ETC=0"]}


@split("progs")
def _(self):
    return self.default_progs()


@split("devel")
def _(self):
    return self.default_devel()
