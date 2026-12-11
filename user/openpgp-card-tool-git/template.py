pkgname = "openpgp-card-tool-git"
pkgver = "0.1.12"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = [
    "dbus-devel",
    "openssl4-devel",
    "pcsc-lite-devel",
    "rust-std",
    "sqlite-devel",
]
depends = ["ccid"]
pkgdesc = "Drop in replacement for gpg in git for usage with OpenPGP cards"
license = "Apache-2.0 OR MIT"
url = "https://codeberg.org/openpgp-card/tool-git"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "b5f4c30e6f1b5123193113dfd0b4e18fba31456e2ef2c57c8d2188ae7d86b9a4"
# weh
options = ["!check"]


def post_install(self):
    self.install_license("LICENSES/MIT.txt")
