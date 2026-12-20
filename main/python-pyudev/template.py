pkgname = "python-pyudev"
pkgver = "0.24.5"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
makedepends = ["udev-devel"]
depends = ["python"]
checkdepends = ["python-pytest", "udev-libs"]
dynamic_shlibs = ["libudev.so.1"]
pkgdesc = "Python bindings to libudev"
license = "LGPL-2.1-or-later"
url = "https://github.com/pyudev/pyudev"
source = f"$(PYPI_SITE)/p/pyudev/pyudev-{pkgver}.tar.gz"
sha256 = "4e7faaec419b81a902d057568101819f448972c0cf448bb9c22203e4fc6a8eb9"
# needs itself installed
options = ["!check"]
