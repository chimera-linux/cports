pkgname = "python-editables"
pkgver = "0.6"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-flit_core",
    "python-installer",
    "python-wheel",
]
checkdepends = ["python-pytest"]
depends = ["python"]
pkgdesc = "Editable installations for Python"
license = "MIT"
url = "https://github.com/pfmoore/editables"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "766d9b40616dbcf5cc920e9db26dd915de999cfab75768ff05b3ebf9c389acb2"
# cycle
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.txt")
