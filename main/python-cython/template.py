pkgname = "python-cython"
pkgver = "3.3.2"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
makedepends = ["python-devel"]
depends = ["python"]
pkgdesc = "C extensions for Python"
license = "Apache-2.0"
url = "https://cython.org"
source = f"$(PYPI_SITE)/c/cython/cython-{pkgver}.tar.gz"
sha256 = "e789d9fd939b74fb8c572fc2b689e3b14bd141ba95243693a546064c8179a1d3"
# check: flaky tests
options = ["!check"]
