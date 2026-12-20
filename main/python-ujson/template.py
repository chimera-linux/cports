pkgname = "python-ujson"
pkgver = "6.1.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-devel",
    "python-installer",
    "python-setuptools_scm",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Native json encoder for Python"
license = "BSD-3-Clause AND TCL"
url = "https://github.com/ultrajson/ultrajson"
source = f"$(PYPI_SITE)/u/ujson/ujson-{pkgver}.tar.gz"
sha256 = "aef7ea4cd9e2e9f8a35c4538a9780d58c80d76c5da66a8dad269b4cc6d930c29"


def post_install(self):
    self.install_license("LICENSE.txt")
