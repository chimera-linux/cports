pkgname = "python-pygls"
pkgver = "3.0.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-poetry-core",
]
depends = [
    "python-cattrs",
    "python-lsprotocol",
]
checkdepends = [
    "python-pytest-asyncio",
    "python-pytest-xdist",
    *depends,
]
pkgdesc = "Language server protocol framework for Python"
license = "Apache-2.0"
url = "https://pygls.readthedocs.io/en/latest"
# no tests in pypi
source = f"https://github.com/openlawlibrary/pygls/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "ed49b91d65158e8c66137fabf6ee288fa1ce7dadb01f4abe2ff540717d1600f6"


def init_check(self):
    self.make_check_args = [
        f"--numprocesses={self.make_jobs}",
        "--dist=worksteal",
    ]
