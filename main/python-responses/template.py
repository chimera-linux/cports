pkgname = "python-responses"
pkgver = "0.26.3"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = [
    "python-pyyaml",
    "python-requests",
    "python-urllib3",
]
checkdepends = [
    "python-pytest-asyncio",
    "python-pytest-httpserver",
    "python-tomli-w",
    *depends,
]
pkgdesc = "Utility library for mocking out the requests python library"
license = "Apache-2.0"
url = "https://github.com/getsentry/responses"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "5f18bd27f20e2b6f5f6a67787101adbaa23961c2ada735eba407ca4946798f8f"
