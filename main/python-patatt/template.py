pkgname = "python-patatt"
pkgver = "0.8.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python-pynacl"]
pkgdesc = "Library that adds cryptographic attestation to e-mail patches"
license = "MIT-0"
url = "https://git.kernel.org/pub/scm/utils/patatt/patatt.git"
source = f"$(PYPI_SITE)/p/patatt/patatt-{pkgver}.tar.gz"
sha256 = "c226b5e7e449a4981b827c48e2586a928fa45b690af19a3892b9279b334f2551"
# no tests
options = ["!check"]


def post_install(self):
    self.install_license("COPYING")
