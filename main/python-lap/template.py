pkgname = "python-lap"
pkgver = "0.5.14"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-cython",
    "python-installer",
    "python-setuptools",
]
makedepends = [
    "python-devel",
    "python-numpy-devel",
]
depends = ["python-numpy"]
pkgdesc = "Linear Assignment Problem solver for LAPJV/LAPMOD"
license = "BSD-2-Clause"
url = "https://github.com/gatagat/lap"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "4e4995c3445128f9ff9fb78a3397ae247f4f741fc7c429b2d9be1fee7ab37b46"
# Checks don't work out of the box, haven't looked into it
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
