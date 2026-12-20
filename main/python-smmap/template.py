pkgname = "python-smmap"
pkgver = "5.0.3"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Python sliding window memory map manager"
license = "BSD-3-Clause"
url = "https://smmap.readthedocs.org"
source = f"$(PYPI_SITE)/s/smmap/smmap-{pkgver}.tar.gz"
sha256 = "4d9debb8b99007ae47165abc08670bd74cb74b5227dda7f643eccc4e9eb5642c"


def post_install(self):
    self.install_license("LICENSE")
