pkgname = "python-socksio"
pkgver = "1.0.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-flit_core",
    "python-installer",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Sans-I/O SOCKS4/5 implementation"
license = "MIT"
url = "https://github.com/sethmlarson/socksio"
source = f"$(PYPI_SITE)/s/socksio/socksio-{pkgver}.tar.gz"
sha256 = "f88beb3da5b5c38b9890469de67d0cb0f9d494b78b106ca1845f96c10b91c4ac"


def post_extract(self):
    self.rm("pytest.ini")


def post_install(self):
    self.install_license("LICENSE")
