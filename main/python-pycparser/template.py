pkgname = "python-pycparser"
pkgver = "3.12"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "C99 parser in Python"
license = "BSD-3-Clause"
url = "https://github.com/eliben/pycparser"
source = f"$(PYPI_SITE)/p/pycparser/pycparser-{pkgver}.tar.gz"
sha256 = "f03387877eab82ce01bbdfd0ba7252ee55a90b1c708d5129e2ce915475cf1db6"
broken_symlinks = ["usr/lib/python3*/site-packages/pycparser/ply"]


def post_install(self):
    self.install_license("LICENSE")
