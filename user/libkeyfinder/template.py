pkgname = "libkeyfinder"
pkgver = "2.2.8"
pkgrel = 0
build_style = "cmake"
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "catch2-devel",
    "fftw-devel",
]
pkgdesc = "Musical key detection library for digital audio"
license = "GPL-3.0-or-later"
url = "https://github.com/mixxxdj/libkeyfinder"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "a54fc6c5ff435bb4b447f175bc97f9081fb5abf0edd5d125e6f5215c8fff4d11"


@split("devel")
def _(self):
    return self.default_devel()
