pkgname = "python-gitpython"
pkgver = "3.2.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python-gitdb"]
pkgdesc = "Python library to interact with Git repos"
license = "BSD-3-Clause"
url = "https://gitpython.readthedocs.org"
source = f"$(PYPI_SITE)/g/GitPython/gitpython-{pkgver}.tar.gz"
sha256 = "0f1229ec5c057bdabdeeda8bda4f17bda679ab33dbccc00f24e6a480553c8613"
# TODO
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
