pkgname = "python-keyring"
pkgver = "25.7.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
    "python-wheel",
]
depends = [
    # TODO: add a global keyring provider dependency
    "python-jaraco.classes",
    "python-jaraco.context",
    "python-jaraco.functools",
]
checkdepends = ["python-pytest", *depends]
pkgdesc = "Store and access your passwords safely"
license = "MIT"
url = "https://github.com/jaraco/keyring"
source = f"$(PYPI_SITE)/k/keyring/keyring-{pkgver}.tar.gz"
sha256 = "fe01bd85eb3f8fb3dd0405defdeac9a5b4f6f0439edbb3149577f244a2e8245b"


def post_install(self):
    self.install_license("LICENSE")
