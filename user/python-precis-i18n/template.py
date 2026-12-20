pkgname = "python-precis-i18n"
pkgver = "1.1.3"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
checkdepends = ["python-pytest"]
pkgdesc = "Internationalized usernames and passwords"
license = "MIT"
url = "https://github.com/byllyfish/precis_i18n"
source = f"$(PYPI_SITE)/p/precis_i18n/precis_i18n-{pkgver}.tar.gz"
sha256 = "9a1c4e6d701f5037a09989087aa0dea43bac56f8b6716abedae0791936a123a4"


def post_install(self):
    self.install_license("LICENSE.txt")
