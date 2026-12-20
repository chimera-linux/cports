pkgname = "python-pip"
pkgver = "26.3.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-flit_core",
    "python-installer",
]
depends = ["python"]
pkgdesc = "Python package manager"
license = "MIT"
url = "https://pip.pypa.io"
source = f"$(PYPI_SITE)/p/pip/pip-{pkgver}.tar.gz"
sha256 = "ee241985dd691cdaad474d27452e5014a546fb24b174c8b6419f8b77792c6a79"
# unpackaged dependencies
options = ["!check"]


def post_extract(self):
    # in tandem with devendor-certifi.patch
    self.rm(self.cwd / "src/pip/_vendor/certifi", recursive=True)


def post_install(self):
    self.install_license("LICENSE.txt")
    # replace shim with symlink
    self.uninstall("usr/bin/pip")
    self.install_link("usr/bin/pip", "pip3")
