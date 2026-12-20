pkgname = "python-rpds-py"
pkgver = "2026.11.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "cargo",
    "python-build",
    "python-installer",
    "python-maturin",
]
makedepends = ["rust-std"]
checkdepends = [
    "python-iniconfig",
    "python-packaging",
    "python-pluggy",
    "python-pytest",
]
depends = ["python"]
pkgdesc = "Python bindings to the Rust rpds crate"
license = "MIT"
url = "https://github.com/crate-py/rpds"
# latest release not on pypi
# source = f"$(PYPI_SITE)/r/rpds-py/rpds_py-{pkgver}.tar.gz"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "7bc144d53398a21ec8863bc0a70e7179cdb60f59859e27198a75aa1a9808c942"


def post_patch(self):
    from cbuild.util import cargo

    cargo.Cargo(self).vendor()


def post_install(self):
    self.install_license("LICENSE")
