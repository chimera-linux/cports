pkgname = "python-jsonpointer"
pkgver = "3.12"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python"]
pkgdesc = "Identify specific nodes in a JSON document"
license = "BSD-3-Clause"
url = "https://github.com/stefankoegl/python-json-pointer"
source = f"$(PYPI_SITE)/j/jsonpointer/jsonpointer-{pkgver}.tar.gz"
sha256 = "7a3dcc11b64053eaa9c549e85e413f8d40a075215f793a331bed9182a14251ae"
# does not use pytest
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.txt")
