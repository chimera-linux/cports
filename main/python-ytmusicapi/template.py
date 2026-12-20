pkgname = "python-ytmusicapi"
pkgver = "1.12.4"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
]
depends = ["python-requests"]
checkdepends = ["python-pytest", *depends]
pkgdesc = "Python library for the Youtube Music API"
license = "MIT"
url = "https://github.com/sigma67/ytmusicapi"
source = f"$(PYPI_SITE)/y/ytmusicapi/ytmusicapi-{pkgver}.tar.gz"
sha256 = "bb9e827aba9f9dac956583c9c9bb6de738a810721d449ab9fd4bb58457fd6d59"
# like all tests need net
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
