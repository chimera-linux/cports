pkgname = "python-pyqt6_sip"
pkgver = "13.13.2"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
makedepends = ["python-devel"]
depends = ["python"]
pkgdesc = "PyQt6 support for python-sip"
license = "custom:sip"
url = "https://www.riverbankcomputing.com/software/sip"
source = f"$(PYPI_SITE)/P/PyQt6_sip/pyqt6_sip-{pkgver}.tar.gz"
sha256 = "a71f0dee08c8a89399bb7c1573de04a54a8c72eeef14cc21385b8a3c11976efa"
# no tests
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
