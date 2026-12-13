pkgname = "bacon"
pkgver = "3.27.0"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable"]
makedepends = ["rust-std"]
pkgdesc = "Background rust code checker"
license = "AGPL-3.0-only"
url = "https://dystroy.org/bacon"
source = f"https://github.com/Canop/bacon/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "399bab77910997682e0753398372e2b4158e93c9fd9ecfdefa6ff214a013d66c"


def post_install(self):
    self.install_license("LICENSE")
