pkgname = "python-truststore"
pkgver = "0.10.5"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-flit_core",
    "python-installer",
]
checkdepends = [
    "python-aiohttp",
    "python-flaky",
    "python-pytest-asyncio",
    "python-pytest-httpserver",
    "python-requests",
    "python-trustme",
]
depends = ["python"]
pkgdesc = "Verify certificates using OS trust stores"
license = "MIT"
url = "https://github.com/sethmlarson/truststore"
source = f"$(PYPI_SITE)/t/truststore/truststore-{pkgver}.tar.gz"
sha256 = "30d36967ccaded5cbb38d602c433f53600036c79d502f4533a49b60a03bbefcd"
# needs internet
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
