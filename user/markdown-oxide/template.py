pkgname = "markdown-oxide"
pkgver = "0.26.0"
pkgrel = 0
build_style = "cargo"
make_install_args = ["--locked"]
hostmakedepends = ["cargo-auditable"]
makedepends = ["rust-std"]
pkgdesc = "PKM Markdown language server"
license = "Apache-2.0"
url = "https://oxide.md"
source = (
    f"https://github.com/Feel-ix-343/markdown-oxide/archive/v{pkgver}.tar.gz"
)
sha256 = "0d43a5f5e18e1426c1405ccff82d6a02d2e6fca4aaf25c2055a52eea662d95ac"
