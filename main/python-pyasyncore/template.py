pkgname = "python-pyasyncore"
pkgver = "1.0.5"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python"]
checkdepends = [
    "python-pytest",
    "python-tests",
]
pkgdesc = "Python asyncore for 3.12"
license = "Python-2.0"
url = "https://github.com/simonrob/pyasyncore"
source = f"$(PYPI_SITE)/p/pyasyncore/pyasyncore-{pkgver}.tar.gz"
sha256 = "dd483d5103a6d59b66b86e0ca2334ad43dca732ff23a0ac5d63c88c52510542e"
# relies on <3.12 unittest imports
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
