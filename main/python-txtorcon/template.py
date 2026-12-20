pkgname = "python-txtorcon"
pkgver = "26.6.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
makedepends = ["python-devel"]
depends = [
    "python-automat",
    "python-cryptography",
    "python-twisted",
    "python-zope.interface",
]
checkdepends = ["lsof", "python-pytest", *depends]
pkgdesc = "Twisted-based Tor controller client"
license = "MIT"
url = "https://txtorcon.readthedocs.io"
source = f"$(PYPI_SITE)/t/txtorcon/txtorcon-{pkgver}.tar.gz"
sha256 = "0408f063a9fcb8df529daca57bb7373ea0f5b4ebaffcd5103754b7c561773f68"


def post_install(self):
    self.install_license("LICENSE")
