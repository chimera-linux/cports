pkgname = "python-dnspython"
pkgver = "2.9.2"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatchling",
    "python-installer",
]
depends = ["python-idna"]
checkdepends = ["python-pytest", *depends]
pkgdesc = "DNS toolkit for Python"
license = "ISC"
url = "https://www.dnspython.org"
source = f"$(PYPI_SITE)/d/dnspython/dnspython-{pkgver}.tar.gz"
sha256 = "8d4d39a513e649d634004ce4d39ade2352efcea472a0247535a5c2d18a9d7ba9"


def post_install(self):
    self.install_license("LICENSE")
