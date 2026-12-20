pkgname = "python-frozenlist"
pkgver = "1.8.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-cython",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
makedepends = ["python-devel"]
checkdepends = ["python-pytest-asyncio"]
depends = ["python"]
pkgdesc = "List-like structure that implements collections.abc.MutableSequence"
license = "Apache-2.0"
url = "https://github.com/aio-libs/frozenlist"
source = f"$(PYPI_SITE)/f/frozenlist/frozenlist-{pkgver}.tar.gz"
sha256 = "3ede829ed8d842f6cd48fc7081d7a41001a56f1f38603f9d49bf3020d59a31ad"
