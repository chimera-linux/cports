pkgname = "python-incremental"
pkgver = "24.11.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatchling",
    "python-installer",
]
depends = ["python"]
pkgdesc = "Library to version your Python objects"
license = "MIT"
url = "https://github.com/twisted/incremental"
source = f"$(PYPI_SITE)/i/incremental/incremental-{pkgver}.tar.gz"
sha256 = "87d3480dbb083c1d736222511a8cf380012a8176c2456d01ef483242abbbcf8c"
# circular with twisted
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
