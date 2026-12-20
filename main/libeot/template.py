pkgname = "libeot"
pkgver = "0.0.4"
pkgrel = 0
build_style = "gnu_configure"
make_dir = "."
hostmakedepends = [
    "automake",
    "pkgconf",
    "slibtool",
]
pkgdesc = "Library for parsing Embedded OpenType"
license = "MPL-2.0"
url = "https://github.com/umanwizard/libeot"
source = f"https://dev-www.libreoffice.org/src/libeot-{pkgver}.tar.xz"
sha256 = "38e99b743aa45f2ecf510154a936b77ed5f44b144e8aed3005dc444fd55d514e"


@split("devel")
def _(self):
    return self.default_devel()
