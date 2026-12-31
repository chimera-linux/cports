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
checkdepends = ["git", "gnupg", "openssh", "python-pytest", *depends]
pkgdesc = "Library that adds cryptographic attestation to e-mail patches"
license = "MIT-0"
url = "https://git.kernel.org/pub/scm/utils/patatt/patatt.git"
# pypi doesn't ship the required sample files for the tests
source = (
    f"https://www.kernel.org/pub/software/devel/patatt/patatt-{pkgver}.tar.xz"
)
sha256 = "80daf0eea4e3f6ce3d53585c5f3f37d7205f0b273ccada375954d42487836adc"


def post_install(self):
    self.install_license("COPYING")
