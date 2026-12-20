pkgname = "python-bidict"
pkgver = "0.24.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
checkdepends = [
    "python-hypothesis",
    "python-pytest",
    "python-pytest-benchmark",
    "python-pytest-xdist",
    "python-sortedcollections",
    "python-typing_extensions",
]
depends = ["python"]
pkgdesc = "Bidirectional mapping library for Python"
license = "MPL-2.0"
url = "https://bidict.readthedocs.io"
source = f"https://github.com/jab/bidict/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "0faeba6d5d5276d5b59ce71809b2f16d18a3d66b07791007714e09d60e8ad8ad"
