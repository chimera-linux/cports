pkgname = "python-pynacl"
pkgver = "1.6.2"
pkgrel = 1
build_style = "python_pep517"
make_build_env = {"SODIUM_INSTALL": "system"}
hostmakedepends = [
    "python-build",
    "python-cffi",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
makedepends = ["libsodium-devel", "python-devel"]
checkdepends = ["python-hypothesis", "python-pytest"]
depends = ["python-cffi"]
pkgdesc = "Python bindings for libsodium"
license = "Apache-2.0"
url = "https://github.com/pyca/pynacl"
source = f"$(PYPI_SITE)/P/PyNaCl/pynacl-{pkgver}.tar.gz"
sha256 = "018494d6d696ae03c7e656e5e74cdfd8ea1326962cc401bcf018f1ed8436811c"
