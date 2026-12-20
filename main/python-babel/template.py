pkgname = "python-babel"
pkgver = "2.19.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatchling",
    "python-installer",
]
depends = ["python", "python-setuptools"]
pkgdesc = "Tools for internationalizing Python applications"
license = "BSD-3-Clause"
url = "https://babel.pocoo.org"
source = f"$(PYPI_SITE)/B/Babel/babel-{pkgver}.tar.gz"
sha256 = "fddd2cbbbac7c299af3c2880be23609c331bd94f0912baca6cb0abfe054dfc27"
# needs pytest, is a dependency of pytest
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
