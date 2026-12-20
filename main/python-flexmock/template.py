pkgname = "python-flexmock"
pkgver = "0.14.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-poetry-core",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Testing library that makes it easy to create mocks, stubs and fakes"
license = "BSD-2-Clause"
url = "https://github.com/flexmock/flexmock"
source = f"$(PYPI_SITE)/f/flexmock/flexmock-{pkgver}.tar.gz"
sha256 = "7877e1da8b648849d522e7a7357a883ae0fa032cbd7248e40afc2f27a0ac2bf4"


def post_install(self):
    self.install_license("LICENSE")
