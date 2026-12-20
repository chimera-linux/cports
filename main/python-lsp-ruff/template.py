pkgname = "python-lsp-ruff"
pkgver = "2.3.4"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = [
    "python-cattrs",
    "python-lsp-server",
    "python-lsprotocol",
    "ruff",
]
checkdepends = ["python-pytest", *depends]
pkgdesc = "Ruff plugin for python-lsp-server"
license = "MIT"
url = "https://github.com/python-lsp/python-lsp-ruff"
source = f"$(PYPI_SITE)/p/python-lsp-ruff/python_lsp_ruff-{pkgver}.tar.gz"
sha256 = "0c101db5ba54390dd0d3401c73b291d909fe5e5295e85ab2cfe9c21d08ef0905"
# for some reason from inside venv ruff python module can't find the bin
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
