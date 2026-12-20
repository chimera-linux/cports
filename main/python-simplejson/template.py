pkgname = "python-simplejson"
pkgver = "4.3.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
makedepends = ["python-devel"]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Python JSON encoder and decoder"
license = "MIT OR AFL-2.1"
url = "https://simplejson.readthedocs.io"
source = f"$(PYPI_SITE)/s/simplejson/simplejson-{pkgver}.tar.gz"
sha256 = "ffe34ab51a0d37e6d1c661a5672df00d2d5e18804e38eac07abffb83fa5ec3d7"
hardening = ["vis", "!cfi"]


def post_install(self):
    self.install_license("LICENSE.txt")
