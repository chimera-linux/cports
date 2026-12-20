pkgname = "python-pyzmq"
pkgver = "27.3.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "ninja",
    "pkgconf",
    "python-build",
    "python-cython",
    "python-installer",
    "python-scikit_build_core",
    "python-setuptools",
]
makedepends = [
    "libzmq-devel",
    "python-devel",
]
checkdepends = ["python-pytest"]
pkgdesc = "Python bindings for ZeroMQ"
license = "BSD-3-Clause"
url = "https://pypi.org/project/pyzmq"
source = f"$(PYPI_SITE)/p/pyzmq/pyzmq-{pkgver}.tar.gz"
sha256 = "bbedb3d1d99babc625f1dd9d7438acefd442b36b75073fd6bc1ef7c0a4b96d56"
# couldn't make it work
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.md")
