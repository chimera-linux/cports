pkgname = "python-vcs_versioning"
pkgver = "2.6.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-packaging",
    "python-setuptools",
    "python-wheel",
]
depends = [
    "python",
]
pkgdesc = "Manage versions by VCS metadata"
license = "MIT"
url = "https://github.com/pypa/setuptools_scm"
source = f"$(PYPI_SITE)/v/vcs_versioning/vcs_versioning-{pkgver}.tar.gz"
sha256 = "22e9159288e2d8bca2fa6f6c31c34c9c66aec157f60e9e526f5d160d2516d60f"
# tests fail when the package is not installed
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.txt")
