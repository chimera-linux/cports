# update with httpcore2
pkgname = "python-httpx2"
pkgver = "2.18.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatchling",
    "python-installer",
    "python-uv-dynamic-versioning",
]
depends = [
    "python-anyio",
    "python-brotli",
    "python-click",
    "python-h2",
    "python-httpcore2",
    "python-idna",
    "python-pygments",
    "python-rich",
    "python-truststore",
]
checkdepends = [
    "python-pytest",
    "python-trustme",
    *depends,
]
pkgdesc = "HTTP client"
license = "BSD-3-Clause"
url = "https://github.com/pydantic/httpx2"
# pypi does not ship tests
source = f"$(PYPI_SITE)/h/httpx2/httpx2-{pkgver}.tar.gz"
sha256 = "f88c9d269efd0b6ee4a8e646a58d2729e91deca8573c99b735de5c9623cb58d6"
# pypi tarball does not have tests and they need more stuff
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.md")
