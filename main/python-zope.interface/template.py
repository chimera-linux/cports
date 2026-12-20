pkgname = "python-zope.interface"
pkgver = "8.7"
pkgrel = 1
build_style = "python_pep517"
# useless setuptools version check
make_build_args = ["--skip-dependency-check"]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
makedepends = ["python-devel"]
depends = ["python-setuptools"]
pkgdesc = "Zope interfaces for Python"
license = "ZPL-2.1"
url = "https://github.com/zopefoundation/zope.interface"
source = f"$(PYPI_SITE)/z/zope.interface/zope_interface-{pkgver}.tar.gz"
sha256 = "0b47b62e8d0d99b24bcdd32f4f2120425e5019c3bee2ad69a0e1d75737487a96"
# not functional yet
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.txt")
