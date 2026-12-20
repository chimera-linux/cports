pkgname = "python-pytest-timeout"
pkgver = "2.5.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
checkdepends = ["python-pexpect", "python-pytest"]
depends = ["python-pytest"]
pkgdesc = "Pytest plugin to abort hanging tests"
license = "MIT"
url = "https://github.com/pytest-dev/pytest-timeout"
source = f"$(PYPI_SITE)/p/pytest-timeout/pytest_timeout-{pkgver}.tar.gz"
sha256 = "68c9d82dfe95fa65712e107010c9344e7d8b4afe8c975a7be0d273d939583a93"
# aaaaa
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
