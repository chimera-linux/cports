pkgname = "python-hpack"
pkgver = "4.2.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python"]
checkdepends = ["python-hypothesis", "python-pytest"]
pkgdesc = "Python implementation of HTTP/2 header encoding"
license = "MIT"
url = "https://github.com/python-hyper/hpack"
source = f"$(PYPI_SITE)/h/hpack/hpack-{pkgver}.tar.gz"
sha256 = "0895cfa3b5531fc65fe439c05eb65144f123bf7a394fcaa56aa423548d8e45c0"


def post_install(self):
    self.install_license("LICENSE")
