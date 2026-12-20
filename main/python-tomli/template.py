pkgname = "python-tomli"
pkgver = "2.5.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = ["python-build", "python-flit_core", "python-installer"]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "TOML parser for Python"
license = "MIT"
url = "https://github.com/hukkin/tomli"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "8d4b735554696bf2b7e3d4505e069f6750b80e4c035fe5f1566f2a241d34dcc3"


def post_install(self):
    self.install_license("LICENSE")
