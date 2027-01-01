pkgname = "codebook-lsp"
pkgver = "0.4.1"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable"]
makedepends = ["rust-std"]
pkgdesc = "Code-aware spell checker with language server implementation"
license = "MIT"
url = "https://github.com/blopker/codebook"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "d0ee5f1003094d7a08be0ca08061b893de7442d552dc500997e089c832850d85"


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "codebook-lsp"))


def post_install(self):
    self.install_license("LICENSE")
