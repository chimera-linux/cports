pkgname = "python-maturin"
pkgver = "1.16.0"
pkgrel = 1
build_style = "python_pep517"
make_build_env = {
    "MATURIN_SETUP_ARGS": "--features=full,native-tls,password-storage"
}
hostmakedepends = [
    "cargo-auditable",
    "pkgconf",
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-setuptools-rust",
    "python-wheel",
]
makedepends = ["rust-std", "openssl4-devel", "zstd-devel"]
checkdepends = ["pytest"]
depends = ["python"]
pkgdesc = "Tool for building and publishing Rust-based Python packages"
license = "Apache-2.0 OR MIT"
url = "https://www.maturin.rs"
source = f"https://github.com/PyO3/maturin/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "b22d15b7dc4f27af50b831af0866bcd901bcce2433182c5b2f252dd420531c0d"
# yeah no
options = ["!check"]


def prepare(self):
    from cbuild.util import cargo

    cargo.Cargo(self).vendor()


def init_build(self):
    from cbuild.util import cargo

    renv = cargo.get_environment(self)
    self.make_env.update(renv)


def post_install(self):
    self.install_license("license-mit")
