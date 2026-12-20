pkgname = "python-identify"
pkgver = "2.6.20"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python-ukkonen"]
checkdepends = [
    "python-pytest",
    *depends,
]
pkgdesc = "File identification library for Python"
license = "MIT"
url = "https://github.com/pre-commit/identify"
# pypi does not have tests
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "ca8d147e36205ba2eb10c9d91e4447669d279b5437ee02b21569c1cc1f11191c"


def post_install(self):
    self.install_license("LICENSE")
