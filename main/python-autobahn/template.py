pkgname = "python-autobahn"
pkgver = "26.11.2"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-cffi",
    "python-hatchling",
    "python-installer",
    "python-setuptools",
]
makedepends = ["python-devel"]
depends = [
    "python-attrs",
    "python-cffi",
    "python-cryptography",
    "python-hyperlink",
    "python-setuptools",
    "python-twisted",
    "python-txaio",
    "python-zope.interface",
]
checkdepends = ["python-pytest", *depends]
pkgdesc = "Python implementation of websocket and WAMP protocols"
license = "MIT"
url = "https://autobahn.readthedocs.io"
source = f"$(PYPI_SITE)/a/autobahn/autobahn-{pkgver}.tar.gz"
sha256 = "01565594de3e1d1aaec7145ef7d6d67ec1c1f51412f6aa426e33f8b787b17bef"
# https://github.com/crossbario/autobahn-python/issues/1117
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
