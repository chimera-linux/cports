pkgname = "python-wheel"
pkgver = "0.48.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-flit_core",
    "python-installer",
]
checkdepends = [
    "python-devel",
    "python-pytest",
    "python-setuptools",
]
depends = ["python"]
pkgdesc = "Built-in package format for Python"
license = "MIT"
url = "https://github.com/pypa/wheel"
source = f"$(PYPI_SITE)/w/wheel/wheel-{pkgver}.tar.gz"
sha256 = "94800765601e9171bf5d58d066e640662842bcedcbab982b2c90787a2c987322"
# cylic
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.txt")
