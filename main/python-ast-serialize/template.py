pkgname = "python-ast-serialize"
pkgver = "0.13.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "cargo",
    "python-build",
    "python-installer",
    "python-maturin",
]
makedepends = ["rust-std"]
depends = ["python"]
pkgdesc = "Python bindings to mypy AST serialization"
license = "MIT"
url = "https://github.com/mypyc/ast_serialize"
source = f"$(PYPI_SITE)/a/ast-serialize/ast_serialize-{pkgver}.tar.gz"
sha256 = "401cc84e8888d4d76f2c8d296fa006ed1a5ff993b6aff90dd777c03973efd025"
# needs a mypy tree
options = ["!check"]


def prepare(self):
    from cbuild.util import cargo

    cargo.Cargo(self).vendor()


def init_build(self):
    from cbuild.util import cargo

    renv = cargo.get_environment(self)
    self.make_env.update(renv)


def post_install(self):
    self.install_license("LICENSE")
