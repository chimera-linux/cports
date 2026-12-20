pkgname = "python-chess"
pkgver = "2.0.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python"]
checkdepends = ["stockfish"]
pkgdesc = "Pure Python chess library with move generation and validation"
license = "GPL-3.0-or-later"
url = "https://github.com/niklasf/python-chess"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "8f85193b1142edeac0a4e2de36c90c708b3a6dab11ef24efd24e9237ef6acddc"
# tests not runnable >=3.13
options = ["!check"]
