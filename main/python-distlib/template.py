pkgname = "python-distlib"
pkgver = "0.4.5"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    "--deselect=tests/test_locators.py::LocatorTestCase",
    "--deselect=tests/test_util.py::UtilTestCase",
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Functions for packaging and distribution of Python software"
license = "PSF-2.0"
url = "https://github.com/vsajip/distlib"
source = f"$(PYPI_SITE)/d/distlib/distlib-{pkgver}.tar.gz"
sha256 = "0e40821787eb8831fad1a5a240bc1492f4b206dac47b2f6307576109a6539020"


def post_install(self):
    self.install_license("LICENSE.txt")
    self.uninstall("usr/lib/python3*/site-packages/distlib/*.exe", glob=True)
