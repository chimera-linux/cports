pkgname = "nodeenv"
pkgver = "1.12.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-setuptools_scm",
]
depends = [
    "gmake",
    "nodejs",
    "python",
]
checkdepends = [
    "python-pytest",
    "python-pytest-mock",
    *depends,
]
pkgdesc = "Tool to create isolated node.js environments"
license = "BSD-3-Clause"
url = "https://github.com/ekalinin/nodeenv"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "f3440cca5e907a733727b799d065ec56a9cd4be99ef5608eee0b7689d137893d"


def post_install(self):
    self.install_license("LICENSE")
