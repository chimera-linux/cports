pkgname = "python-protobuf"
pkgver = "7.37.0"
pkgrel = 0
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
sha256 = "0d80590cc4d9a7b0ef96537fe9e4dcb5abc9219eea11c8f1db59156940a8ea68"
# meeeeh
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
