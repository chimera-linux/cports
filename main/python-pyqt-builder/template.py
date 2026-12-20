pkgname = "python-pyqt-builder"
pkgver = "1.22.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
]
depends = ["python"]
pkgdesc = "PEP517 backend for PyQt projects"
license = "custom:sip"
url = "https://github.com/Python-PyQt/PyQt-builder"
source = f"$(PYPI_SITE)/P/PyQt-builder/pyqt_builder-{pkgver}.tar.gz"
sha256 = "7d1ca8bfa4f95460ff13f4e663efa78d35da3737aef67ba5fd051975d3fdb0f4"
# no tests
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
