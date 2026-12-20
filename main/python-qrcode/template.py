pkgname = "python-qrcode"
pkgver = "8.3.1"
pkgrel = 1
build_style = "python_pep517"
make_check_args = ["--ignore=qrcode/tests/test_release.py"]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-poetry-core",
]
depends = ["python-pypng"]
checkdepends = ["python-pytest", *depends]
pkgdesc = "Python QR code image generator"
license = "BSD-3-Clause"
url = "https://github.com/lincolnloop/python-qrcode"
source = f"$(PYPI_SITE)/q/qrcode/qrcode-{pkgver}.tar.gz"
sha256 = "1cfeaea9b4412af65ed8a9975473e892d00e6e2fee81fa1ba2d4c6e75a103760"


def post_install(self):
    self.install_license("LICENSE")
