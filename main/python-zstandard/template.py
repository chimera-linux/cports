pkgname = "python-zstandard"
pkgver = "0.26.0"
pkgrel = 1
build_style = "python_pep517"
make_build_args = ["--skip-dependency-check"]
hostmakedepends = [
    "python-build",
    "python-cffi",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
makedepends = ["python-devel"]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Python bindings to the Zstandard compression library"
license = "BSD-3-Clause"
url = "https://github.com/indygreg/python-zstandard"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "580e1f6791906f9d5455fe0e803bce0f92a428670990fa2d564217db2c6b2ae5"
# tests fail to find internal modules due to cwd
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
