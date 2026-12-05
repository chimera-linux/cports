pkgname = "python-immutabledict"
pkgver = "4.3.1"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
makedepends = [
    "python-poetry-core",
]
checkdepends = [
    "python-pytest",
]
depends = ["python"]
pkgdesc = "Immutable wrapper around dictionaries"
license = "MIT"
url = "https://github.com/corenting/immutabledict"
source = f"$(PYPI_SITE)/i/immutabledict/immutabledict-{pkgver}.tar.gz"
sha256 = "f844a669106cfdc73f47b1a9da003782fb17dc955a54c80972e0d93d1c63c514"


def post_install(self):
    self.install_license("LICENSE")
