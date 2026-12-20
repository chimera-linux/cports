pkgname = "python-psutil"
pkgver = "7.2.2"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-devel",
    "python-installer",
    "python-setuptools",
]
makedepends = ["linux-headers"]
checkdepends = ["python-pytest-xdist"]
depends = ["python"]
pkgdesc = "Process and system monitoring module for Python"
license = "BSD-3-Clause"
url = "https://github.com/giampaolo/psutil"
source = f"$(PYPI_SITE)/p/psutil/psutil-{pkgver}.tar.gz"
sha256 = "0746f5f8d406af344fd547f1c8daa5f5c33dbc293bb8d6a16d80b4bb88f59372"
# cwd import memes
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
