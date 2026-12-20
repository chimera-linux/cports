pkgname = "python-blockbuster"
pkgver = "1.5.29"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    # needs internet
    "--deselect=tests/test_blockbuster.py::test_ssl_socket",
]
hostmakedepends = [
    "python-build",
    "python-hatchling",
    "python-installer",
]
depends = ["python-forbiddenfruit"]
checkdepends = [
    "python-pytest-asyncio",
    "python-pytest-benchmark",
    "python-requests",
    *depends,
]
pkgdesc = "Utility to detect blocking calls in async event loop"
license = "Apache-2.0"
url = "https://github.com/cbornet/blockbuster"
# pypi is outdated
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "93067e0971c8f82257402e156b8003c8ec9c46185a8457a5de3319b1cbff8456"
