pkgname = "python-click"
pkgver = "8.5.1"
pkgrel = 1
build_style = "python_pep517"
# can behave weirdly
make_check_args = ["--deselect", "tests/test_utils.py::test_echo_via_pager"]
hostmakedepends = [
    "python-build",
    "python-flit_core",
    "python-installer",
]
depends = ["python"]
checkdepends = ["less", "python-pytest"]
pkgdesc = "Python module for command line interfaces"
license = "BSD-3-Clause"
url = "https://palletsprojects.com/p/click"
source = f"$(PYPI_SITE)/c/click/click-{pkgver}.tar.gz"
sha256 = "9bbfada76703fd1d784b83eea012e3e8c6a001a876543ef104fa56aaaeb072b4"


def post_install(self):
    self.install_license("LICENSE.txt")
