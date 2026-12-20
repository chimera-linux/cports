pkgname = "python-imagesize"
pkgver = "2.0.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
checkdepends = ["python-pytest"]
depends = ["python"]
pkgdesc = "Python3 library to get image size from png/jpeg/jpeg2000/gif file"
license = "MIT"
url = "https://github.com/shibukawa/imagesize_py"
source = f"$(PYPI_SITE)/i/imagesize/imagesize-{pkgver}.tar.gz"
sha256 = "b2ba6a4dea487a7ebcd53248d3476aca449d30db12a2dde5e0c5ca9624fd77e5"
# dependency of pytest
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.rst")
