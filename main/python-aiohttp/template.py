pkgname = "python-aiohttp"
pkgver = "3.14.5"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-pkgconfig",
    "python-setuptools",
    "python-wheel",
]
makedepends = ["python-devel"]
depends = [
    "python-aiohappyeyeballs",
    "python-aiosignal",
    "python-attrs",
    "python-frozenlist",
    "python-multidict",
    "python-propcache",
    "python-yarl",
]
checkdepends = [
    "python-pytest-asyncio",
    "python-pytest-timeout",
    "python-pytest-xdist",
    *depends,
]
pkgdesc = "HTTP client/server for asyncio"
license = "Apache-2.0"
url = "https://aiohttp.readthedocs.io"
source = f"$(PYPI_SITE)/a/aiohttp/aiohttp-{pkgver}.tar.gz"
sha256 = "5558a7f5a05af9ecf744af91e5baefc436f93c9333e656c27ec253f9a6bbe178"
# half passes, native module shenanigans
options = ["!check"]
