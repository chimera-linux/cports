pkgname = "python-pyflakes"
pkgver = "4.1.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Python code linter"
license = "MIT"
url = "https://github.com/PyCQA/pyflakes"
source = f"$(PYPI_SITE)/p/pyflakes/pyflakes-{pkgver}.tar.gz"
sha256 = "592beb57058eb82eb190fb7514f2081c555c51000b029ff71286a681e6cf2f83"


def post_install(self):
    self.install_license("LICENSE")
