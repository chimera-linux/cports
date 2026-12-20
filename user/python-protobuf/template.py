pkgname = "python-protobuf"
pkgver = "7.37.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "protobuf-protoc",
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
makedepends = [
    "protobuf-devel",
    "python-devel",
]
pkgdesc = "Python bindings for protobuf"
license = "BSD-3-Clause"
url = "https://protobuf.dev"
source = f"$(PYPI_SITE)/p/protobuf/protobuf-{pkgver}.tar.gz"
sha256 = "31850dc4fd9169be656bcf8f02821cf58f952e50470e5d528490e07d0cdf6019"
# meeeeh
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
