pkgname = "python-cffi"
pkgver = "2.1.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "libffi8-devel",
    "python-build",
    "python-installer",
    "python-setuptools",
]
makedepends = ["libffi8-devel", "python-devel"]
depends = ["python-pycparser"]
checkdepends = ["python-pycparser", "python-pytest"]
pkgdesc = "C FFI for Python"
license = "MIT"
url = "https://cffi.readthedocs.io"
source = f"$(PYPI_SITE)/c/cffi/cffi-{pkgver}.tar.gz"
sha256 = "dd31f52ea1086513bb9df30f8fcee9b8918323ae067a3d5b78bc826a000712be"
# tests crash on loongarch64
hardening = ["!int"]


def post_install(self):
    self.install_license("LICENSE")
