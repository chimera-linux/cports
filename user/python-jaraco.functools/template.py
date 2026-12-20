pkgname = "python-jaraco.functools"
pkgver = "4.6.0"
pkgrel = 1
build_style = "python_pep517"
make_check_args = ["--deselect=test_functools.py"]  # unpackaged deps
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
    "python-wheel",
]
depends = ["python-more-itertools"]
checkdepends = [
    "python-jaraco.classes",
    "python-pytest",
    *depends,
]
pkgdesc = "Functools like those found in stdlib"
license = "MIT"
url = "https://github.com/jaraco/jaraco.functools"
source = f"$(PYPI_SITE)/j/jaraco_functools/jaraco_functools-{pkgver}.tar.gz"
sha256 = "880c577ec9720b3a052d5bc611fb9f2269b3d87902ef42440df443b88e443280"


def post_install(self):
    self.install_license("LICENSE")
