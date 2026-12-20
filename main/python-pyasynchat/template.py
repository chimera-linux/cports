pkgname = "python-pyasynchat"
pkgver = "1.0.5"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python-pyasyncore"]
checkdepends = [
    "python-pytest",
    "python-tests",
    *depends,
]
pkgdesc = "Python asynchat for 3.12"
license = "Python-2.0"
url = "https://github.com/simonrob/pyasynchat"
source = f"$(PYPI_SITE)/p/pyasynchat/pyasynchat-{pkgver}.tar.gz"
sha256 = "36665473ae730dac51e6d7dad70f8295962120c830ab692f0a31efba32687e24"


def post_install(self):
    self.install_license("LICENSE")
