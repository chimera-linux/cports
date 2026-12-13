pkgname = "python-service-identity"
pkgver = "26.1.0"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = ["python-build", "python-installer", "python-hatch_vcs"]
depends = [
    "python-attrs",
    "python-openssl",
    "python-pyasn1",
    "python-pyasn1_modules",
    "python-six",
]
checkdepends = ["python-pytest", *depends]
pkgdesc = "Service identity verification for Python"
license = "MIT"
url = "https://github.com/pyca/service-identity"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "5f72da1413dd16fdbe3137237b22eeea78cebdeab1fb11c548829f6d54c238e1"


def post_install(self):
    self.install_license("LICENSE")
