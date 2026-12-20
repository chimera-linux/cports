pkgname = "python-brotli"
pkgver = "1.2.1"
pkgrel = 1
build_style = "python_pep517"
make_build_env = {"USE_SYSTEM_BROTLI": "1"}
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-pkgconfig",
    "python-setuptools",
    "python-wheel",
]
makedepends = [
    "brotli-devel",
    "python-devel",
]
checkdepends = ["python-pytest"]
depends = ["python"]
pkgdesc = "Python bindings for the Brotli compression library"
license = "MIT"
url = "https://github.com/google/brotli"
source = f"$(PYPI_SITE)/b/brotli/brotli-{pkgver}.tar.gz"
sha256 = "02b2f7b5a83485efe448a44ddf7983def05c3bb1dcf917d4f7154070260e13de"


def post_install(self):
    self.install_license("LICENSE")
