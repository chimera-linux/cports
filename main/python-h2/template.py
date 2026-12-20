pkgname = "python-h2"
pkgver = "4.4.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python-hpack", "python-hyperframe"]
checkdepends = ["python-pytest", "python-hypothesis", *depends]
pkgdesc = "Python implementation of HTTP/2 state machine"
license = "MIT"
url = "https://github.com/python-hyper/h2"
source = f"$(PYPI_SITE)/h/h2/h2-{pkgver}.tar.gz"
sha256 = "4e866ffb1a869ae14dd9b5e6beb5c24a13da0495ad72b65925ded182521c1516"
# unpackaged checkdepends
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
