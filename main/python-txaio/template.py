pkgname = "python-txaio"
pkgver = "26.11.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatchling",
    "python-installer",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Python compatibility API between asyncio/Twisted"
license = "MIT"
url = "https://txaio.readthedocs.io"
source = f"$(PYPI_SITE)/t/txaio/txaio-{pkgver}.tar.gz"
sha256 = "036e11153f7cf73351ad4d001dbda3b139941cac0708a39b8fb663482383d3d9"
# Wants deprecated trollius
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
