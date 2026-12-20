pkgname = "python-pytest-rerunfailures"
pkgver = "16.7"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python-pytest"]
checkdepends = [*depends]
pkgdesc = "Pytest plugin to rerun failed tests multiple times"
license = "MPL-2.0"
url = "https://github.com/pytest-dev/pytest-rerunfailures"
source = (
    f"$(PYPI_SITE)/p/pytest-rerunfailures/pytest_rerunfailures-{pkgver}.tar.gz"
)
sha256 = "6956ddfb65ca1d07e7e3d99e2c5359d82300f4cb062e6049563bd2c106f72d5c"
