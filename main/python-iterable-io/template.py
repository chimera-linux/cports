pkgname = "python-iterable-io"
pkgver = "1.0.4"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatchling",
    "python-installer",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Python library to adapt iterables to a file-like interface"
license = "LGPL-3.0-only"
url = "https://github.com/pR0Ps/iterable-io"
source = f"$(PYPI_SITE)/i/iterable-io/iterable_io-{pkgver}.tar.gz"
sha256 = "63b5b394aedbc61b4409a0d213130a4d153c602d1eac9dcff860a43ae0340405"
