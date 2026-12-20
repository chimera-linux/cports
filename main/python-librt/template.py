pkgname = "python-librt"
pkgver = "0.17.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
makedepends = ["python-devel"]
depends = ["python"]
pkgdesc = "Runtime library for mypyc"
license = "MIT"
url = "https://github.com/mypyc/librt"
source = f"$(PYPI_SITE)/l/librt/librt-{pkgver}.tar.gz"
sha256 = "fd18d1f708f78577556a7d76505048b9e3ad6ff61b8d9c91616a5a3f1e6c770b"
# dependency of pytest
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
