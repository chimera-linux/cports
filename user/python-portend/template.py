pkgname = "python-portend"
pkgver = "3.2.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
    "python-wheel",
]
depends = ["python-tempora"]
checkdepends = ["python-pytest", *depends]
pkgdesc = "TCP port monitoring and discovery"
license = "MIT"
url = "https://github.com/jaraco/portend"
source = f"$(PYPI_SITE)/p/portend/portend-{pkgver}.tar.gz"
sha256 = "aa9d40ab1f9e14bdb7d401f42210df35d017c9b97991baeb18568cedfb8c6489"


def post_install(self):
    self.install_license("LICENSE")
