pkgname = "scons"
pkgver = "4.11.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python"]
pkgdesc = "Build system nobody likes"
license = "MIT"
url = "https://scons.org"
source = f"https://github.com/SCons/scons/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "9087b5068572e9e4d9347c987e3fa5ab0edf3fa84935f7ac5c0508792bb7a776"
# uhhh, nah
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
