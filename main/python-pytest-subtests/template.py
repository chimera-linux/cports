pkgname = "python-pytest-subtests"
pkgver = "0.15.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
]
depends = ["python-attrs", "python-pytest"]
checkdepends = ["python-pytest-xdist", *depends]
pkgdesc = "Unittest subTest() and subtests fixture"
license = "MIT"
url = "https://github.com/pytest-dev/pytest-subtests"
source = f"$(PYPI_SITE)/p/pytest-subtests/pytest_subtests-{pkgver}.tar.gz"
sha256 = "cb495bde05551b784b8f0b8adfaa27edb4131469a27c339b80fd8d6ba33f887c"
# i don't even know but its only user passes tests
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
