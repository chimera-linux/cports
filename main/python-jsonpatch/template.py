pkgname = "python-jsonpatch"
pkgver = "1.49"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python-jsonpointer"]
pkgdesc = "Apply JSON patches"
license = "BSD-3-Clause"
url = "https://github.com/stefankoegl/python-json-patch"
source = f"$(PYPI_SITE)/j/jsonpatch/jsonpatch-{pkgver}.tar.gz"
sha256 = "6cda5c2a85f8be92056a05122e57aedfe5e7580ff9e0c62624071cd5f45465cb"
# does not use pytest
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
