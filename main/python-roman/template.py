pkgname = "python-roman"
pkgver = "5.3"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python"]
pkgdesc = "Integer to Roman numerals converter"
license = "ZPL-2.1"
url = "https://github.com/zopefoundation/roman"
source = f"$(PYPI_SITE)/r/roman/roman-{pkgver}.tar.gz"
sha256 = "8289efa44bb089af36dc577d2dcbffaccc7435e6596a150dadca4bbd23dd2994"
# not properly set up for tests
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.txt")
