pkgname = "python-pyproject-metadata"
pkgver = "0.12.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-flit_core",
    "python-installer",
]
checkdepends = ["python-pytest"]
depends = ["python-packaging"]
pkgdesc = "PEP 621 metadata parsing"
license = "MIT"
url = "https://github.com/pypa/pyproject-metadata"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "780315afa93ff19a76df85f0a7db2a2984763ef7728f81383513974f4061366a"


def post_install(self):
    self.install_license("LICENSE")
