pkgname = "python-urllib3"
pkgver = "2.8.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatch_vcs",
    "python-hatchling",
    "python-installer",
    "python-setuptools_scm",
]
depends = ["python"]
pkgdesc = "HTTP library with thread-safe connection pooling"
license = "MIT"
url = "https://urllib3.readthedocs.io"
source = f"$(PYPI_SITE)/u/urllib3/urllib3-{pkgver}.tar.gz"
sha256 = "e7d3300530d62cdca7358781619e2d9ec169098e948ec0a2c5bef45b652f6b95"
# unpackaged dependency
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.txt")
