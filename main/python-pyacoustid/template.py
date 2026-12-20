pkgname = "python-pyacoustid"
pkgver = "1.3.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-poetry-core",
]
depends = [
    "chromaprint",
    "python-audioread",
    "python-requests",
]
pkgdesc = "Python bindings for Chromaprint and Acoustid"
license = "MIT"
url = "https://github.com/beetbox/pyacoustid"
source = (
    f"https://github.com/beetbox/pyacoustid/archive/refs/tags/v{pkgver}.tar.gz"
)
sha256 = "d1b52185ed5b6f9775fd3bacbe75c9c28def5da23e47c8e2b1a4ee1d3511d907"
# no tests
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
