pkgname = "python-objgraph"
pkgver = "3.7.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["graphviz", "python"]
pkgdesc = "Draw Python object reference graphs with graphviz"
license = "MIT"
url = "https://mg.pov.lt/objgraph"
source = f"$(PYPI_SITE)/o/objgraph/objgraph-{pkgver}.tar.gz"
sha256 = "b6ef4b244217410509b257970413b01a979d54df48d2d4055b6941e8679ddbbb"
# no tests
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
