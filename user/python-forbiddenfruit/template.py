pkgname = "python-forbiddenfruit"
pkgver = "0.1.5"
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
pkgdesc = "Patch Python built-in objects"
license = "GPL-3.0-or-later OR MIT"
url = "https://github.com/clarete/forbiddenfruit"
source = f"$(PYPI_SITE)/f/forbiddenfruit/forbiddenfruit-{pkgver}.tar.gz"
sha256 = "786de92f86b9bcb028286ac96911740f6bf2bbe8f4604c8a3ee1ad6b362d4df9"
# can't import ffruit
options = ["!check"]


def post_install(self):
    self.install_license("COPYING.mit")
