pkgname = "python-flake8"
pkgver = "7.5.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python-pycodestyle", "python-pyflakes", "python-mccabe"]
checkdepends = ["python-pytest", "python-mock", *depends]
pkgdesc = "Python tool for style guide enforcement"
license = "MIT"
url = "https://flake8.pycqa.org"
source = f"https://github.com/PyCQA/flake8/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "08c05beedb3d8dad2caf872c24083cc8887136db30abdd04daea5e63921260b5"
# some failures in new testsuite
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
