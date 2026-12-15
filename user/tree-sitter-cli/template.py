pkgname = "tree-sitter-cli"
# match to tree-sitter
pkgver = "0.27.3"
pkgrel = 0
build_style = "cargo"
make_build_args = ["-p", "tree-sitter-cli"]
make_check_args = [*make_build_args]
hostmakedepends = ["cargo-auditable", "cmake"]
makedepends = ["rust-std"]
pkgdesc = "Parser generator tool for tree-sitter bindings"
license = "MIT"
url = "https://tree-sitter.github.io/tree-sitter"
source = f"https://github.com/tree-sitter/tree-sitter/archive/v{pkgver}.tar.gz"
sha256 = "4aa0c32f52ea3088a26e96caded6c663ff8f10069a0e11011f15f320c0e0e0d7"
# requires fetching fixtures
options = ["!check"]

if self.profile.arch in ["aarch64", "x86_64"]:
    make_build_args += ["--features", "wasm"]
    make_check_args += ["--features", "wasm"]


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "tree-sitter"))
    self.install_license("LICENSE")
