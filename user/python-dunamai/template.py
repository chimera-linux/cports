pkgname = "python-dunamai"
pkgver = "1.26.5"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-poetry-core",
]
checkdepends = ["python-pytest"]
depends = ["python-packaging"]
pkgdesc = "Dynamic versioning library and CLI"
license = "MIT"
url = "https://github.com/mtkennerly/dunamai"
source = f"$(PYPI_SITE)/d/dunamai/dunamai-{pkgver}.tar.gz"
sha256 = "b1435d8d2b0aceef240cde8e8f6ba910e85b1aa0e22fa9e21454d2d22fb0a89c"
# needs VCS to perform test
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
