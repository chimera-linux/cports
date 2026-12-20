pkgname = "python-jaraco.context"
pkgver = "6.1.2"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
    "python-wheel",
]
checkdepends = [
    "python-jaraco.functools",
    "python-portend",
    "python-pytest",
    "python-tempora",
]
pkgdesc = "Python decorators and context managers"
license = "MIT"
url = "https://github.com/jaraco/jaraco.context"
source = f"$(PYPI_SITE)/j/jaraco.context/jaraco_context-{pkgver}.tar.gz"
sha256 = "f1a6c9d391e661cc5b8d39861ff077a7dc24dc23833ccee564b234b81c82dfe3"
# check is cyclic via portend
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
