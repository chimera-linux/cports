pkgname = "kissfft"
pkgver = "131.2.0"
pkgrel = 0
build_style = "cmake"
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
    "python",
]
makedepends = [
    "fftw-devel",
    "libpng-devel",
]
checkdepends = ["python-numpy"]
pkgdesc = "Fast Fourier Transform library"
license = "BSD-3-Clause"
url = "https://github.com/mborgerding/kissfft"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "205a8f6a448ef12b091f8ac6a514b5091bb5f6b0b543431ed75f673116cf5cbf"


def post_install(self):
    self.install_license("LICENSES/BSD-3-Clause")


@split("devel")
def _(self):
    return self.default_devel()
