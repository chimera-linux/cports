pkgname = "python-python_discovery"
pkgver = "1.9.15"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatch_vcs",
    "python-hatchling",
    "python-installer",
]
depends = ["python-filelock", "python-platformdirs"]
checkdepends = ["python-pytest", "python-pytest-mock", *depends]
pkgdesc = "Library for finding Python interpreters"
license = "MIT"
url = "https://python-discovery.readthedocs.io/en/latest"
source = f"$(PYPI_SITE)/p/python-discovery/python_discovery-{pkgver}.tar.gz"
sha256 = "8d15f34d9132be6d6c9aa3293f46a793341172c5f12aeefd591daa3adcc61d12"


def post_install(self):
    self.install_license("LICENSE")
