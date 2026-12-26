pkgname = "cargo-deny"
pkgver = "0.22.3"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = ["rust-std", "zstd-devel"]
depends = ["ca-certificates"]
pkgdesc = "Cargo plugin for linting dependencies"
license = "MIT OR Apache-2.0"
url = "https://github.com/EmbarkStudios/cargo-deny"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "74d762e76b79d1d09250ae21f85a0461c2904c0de9558e13400c55dc843c9276"
# TODO
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE-MIT")
