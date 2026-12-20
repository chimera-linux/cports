pkgname = "python-hid"
pkgver = "1.0.9"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python", "hidapi"]
pkgdesc = "Python bindings for hidapi"
license = "MIT"
url = "https://github.com/apmorton/pyhidapi"
source = f"$(PYPI_SITE)/h/hid/hid-{pkgver}.tar.gz"
sha256 = "f4471f11f0e176d1b0cb1b243e55498cc90347a3aede735655304395694ac182"
# no tests
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
