pkgname = "python-pytest-asyncio"
pkgver = "1.5.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
]
depends = ["python-pytest"]
checkdepends = ["python-hypothesis", *depends]
pkgdesc = "Asyncio support for pytest"
license = "Apache-2.0"
url = "https://github.com/pytest-dev/pytest-asyncio"
source = f"$(PYPI_SITE)/p/pytest-asyncio/pytest_asyncio-{pkgver}.tar.gz"
sha256 = "92c8fa83ca419fd0d4bd6a34df6520dae435841d3733c319343249492adf37f7"
