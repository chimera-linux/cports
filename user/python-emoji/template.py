pkgname = "python-emoji"
pkgver = "2.16.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
checkdepends = ["python-pytest"]
pkgdesc = "Python library for emoji support"
license = "BSD-3-Clause"
url = "https://github.com/carpedm20/emoji"
source = f"$(PYPI_SITE)/e/emoji/emoji-{pkgver}.tar.gz"
sha256 = "ff9e9b1c48389ef78ed1787e7693c555e84e6bb9bac16be1fd65e1616dbf80c8"


def post_install(self):
    self.install_license("LICENSE.txt")
