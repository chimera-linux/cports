pkgname = "python-pkgconfig"
pkgver = "1.6.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = ["python-build", "python-poetry-core", "python-installer"]
depends = ["pkgconf", "python"]
checkdepends = [
    "openssl4-devel",
    "python-pytest",
    "python-setuptools",
    *depends,
]
pkgdesc = "Python interface to pkg-config"
license = "MIT"
url = "https://github.com/matze/pkgconfig"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "2a0d7626fcb7ee97713c134a30aeb4bc22d06599fa92a3ed95d55debd5a289ff"


def post_install(self):
    self.install_license("LICENSE")
