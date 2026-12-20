pkgname = "python-pytest-httpserver"
pkgver = "1.2.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-poetry-core",
]
depends = ["python-werkzeug"]
checkdepends = ["python-pytest", "python-requests", *depends]
pkgdesc = "Pytest http server extension"
license = "MIT"
url = "https://github.com/csernazs/pytest-httpserver"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "fe1665a7580df0e65c407f170cad61958faed37473991bb0e20e24e6375c6c55"


def post_install(self):
    self.install_license("LICENSE")
