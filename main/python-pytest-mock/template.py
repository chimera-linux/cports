pkgname = "python-pytest-mock"
pkgver = "3.17.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
]
depends = ["python-mock", "python-pytest"]
checkdepends = ["python-pytest-asyncio", *depends]
pkgdesc = "Thin-wrapper around the mock package for easier use with pytest"
license = "MIT"
url = "https://pytest-mock.readthedocs.io/en/latest/index.html"
source = f"$(PYPI_SITE)/p/pytest-mock/pytest_mock-{pkgver}.tar.gz"
sha256 = "e36576e0985e01027e999891e7a966c67822d40c89ef1b4c8b6e22737e3590b4"


def post_install(self):
    self.install_license("LICENSE")
