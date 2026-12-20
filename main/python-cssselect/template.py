pkgname = "python-cssselect"
pkgver = "1.6.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatchling",
    "python-installer",
]
depends = ["python"]
checkdepends = [
    "python-lxml",
    "python-pytest",
]
pkgdesc = "Python module for CSS selectors"
license = "BSD-3-Clause"
url = "https://cssselect.readthedocs.io/en/latest"
source = f"$(PYPI_SITE)/c/cssselect/cssselect-{pkgver}.tar.gz"
sha256 = "8c83a7139e97b93aa5ebdc0f46e785f7056a08a8bf201e597a6a2629d7eb11db"


def post_install(self):
    self.install_license("LICENSE")
