pkgname = "python-kiwisolver"
pkgver = "1.5.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-cppy",
    "python-installer",
    "python-setuptools",
    "python-setuptools_scm",
]
makedepends = [
    "python-devel",
]
checkdepends = [
    "python-pytest",
]
pkgdesc = "Cassowary constraint solver"
license = "BSD-3-Clause"
url = "https://kiwisolver.readthedocs.io"
source = f"https://github.com/nucleic/kiwi/releases/download/{pkgver}/kiwisolver-{pkgver}.tar.gz"
sha256 = "f1303ef2eec81262a4b708c3e858afe58d7c75ad91c1c05266eda7673369859a"


def post_install(self):
    self.install_license("LICENSE")
