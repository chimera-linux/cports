pkgname = "python-h11"
pkgver = "0.16.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python"]
checkdepends = [
    "python-pytest",
]
pkgdesc = "Implementation of HTTP/1.1"
license = "MIT"
url = "https://github.com/python-hyper/h11"
source = f"$(PYPI_SITE)/h/h11/h11-{pkgver}.tar.gz"
sha256 = "4e35b956cf45792e4caa5885e69fba00bdbc6ffafbfa020300e549b208ee5ff1"


def post_install(self):
    self.install_license("LICENSE.txt")
