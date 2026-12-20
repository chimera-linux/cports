pkgname = "python-gnupg"
pkgver = "0.5.7"
pkgrel = 1
build_style = "python_pep517"
make_check_env = {"NO_EXTERNAL_TESTS": "1"}
hostmakedepends = ["python-build", "python-installer", "python-setuptools"]
depends = ["gnupg", "python"]
checkdepends = ["python-pytest", *depends]
pkgdesc = "Python bindings for GnuPG"
license = "BSD-3-Clause"
url = "https://docs.red-dove.com/python-gnupg"
source = (
    f"https://github.com/vsajip/python-gnupg/archive/refs/tags/{pkgver}.tar.gz"
)
sha256 = "1faf72ed11ba34b1eb1e7d04e22dd4e2a12a87024bd08dc887b8bfe75accb14f"


def post_install(self):
    self.install_license("LICENSE.txt")
