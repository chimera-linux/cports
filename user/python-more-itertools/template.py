pkgname = "python-more-itertools"
pkgver = "11.2.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-flit_core",
    "python-installer",
]
checkdepends = ["python-pytest"]
pkgdesc = "More routines for operating on iterables, beyond itertools"
license = "MIT"
url = "https://github.com/more-itertools/more-itertools"
source = f"$(PYPI_SITE)/m/more-itertools/more_itertools-{pkgver}.tar.gz"
sha256 = "cbf08fd0af284dc69718b9b76a8e6203df624d70209ea511e4219d350c856f63"


def post_install(self):
    self.install_license("LICENSE")
