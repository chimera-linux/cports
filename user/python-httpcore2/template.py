# update with httpx2
pkgname = "python-httpcore2"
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
    "python-h11",
    "python-h2",
    "python-socksio",
    "python-trio",
    "python-truststore",
]
checkdepends = [
    "python-pytest",
    *depends,
]
pkgdesc = "HTTP client"
license = "BSD-3-Clause"
url = "https://github.com/pydantic/httpx2"
source = f"$(PYPI_SITE)/h/httpcore2/httpcore2-{pkgver}.tar.gz"
sha256 = "102fedc5041ea203b7776445c5a3a41566d8225b030a4bb33cd9c7486645cd5e"
# tests are in the workspace and they need more stuff
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.md")
