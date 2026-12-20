pkgname = "python-poetry-core"
pkgver = "2.5.0"
pkgrel = 1
build_style = "python_pep517"
make_check_args = ["--ignore", "tests/vcs/test_vcs.py"]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = [
    "python-fastjsonschema",
    "python-lark-parser",
    "python-packaging",
]
checkdepends = [
    "python-devel",
    "python-pytest-mock",
    "python-tomli-w",
    "python-trove-classifiers",
]
pkgdesc = "PEP517 build backend for Poetry"
license = "MIT"
url = "https://github.com/python-poetry/poetry-core"
source = f"$(PYPI_SITE)/p/poetry_core/poetry_core-{pkgver}.tar.gz"
sha256 = "81d04c9253b19d0604718268d781867c8f7b2128e5b25bbf1e84141eec6b89c4"


def post_install(self):
    self.install_license("LICENSE")
    # prune vendored modules
    self.uninstall(
        "usr/lib/python*/site-packages/poetry/core/_vendor", glob=True
    )
