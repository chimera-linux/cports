pkgname = "python-pysequoia"
pkgver = "0.1.37"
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
    "python-pytest",
]
depends = ["python"]
pkgdesc = "OpenPGP in Python using Sequoia PGP"
license = "Apache-2.0"
url = "https://github.com/wiktor-k/pysequoia"
source = f"$(PYPI_SITE)/p/pysequoia/pysequoia-{pkgver}.tar.gz"
sha256 = "dd03efec9ab0b035f5d3d899f02e159150bdee17049ee0185658c593e89dee2c"


def prepare(self):
    from cbuild.util import cargo

    cargo.Cargo(self).vendor()


def init_build(self):
    from cbuild.util import cargo

    renv = cargo.get_environment(self)
    self.make_env.update(renv)
