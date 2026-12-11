pkgname = "monolith"
pkgver = "2.12.0"
pkgrel = 0
build_style = "cargo"
prepare_after_patch = True
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = [
    "openssl4-devel",
    "rust-std",
]
pkgdesc = "CLI tool for saving complete web pages as a single HTML file"
license = "CC0-1.0"
url = "https://github.com/Y2Z/monolith"
source = f"{url}/archive/v{pkgver}/monolith-{pkgver}.tar.gz"
sha256 = "57e452913097c13614ef9c76d95264571a8580f30f6d4d52e6eea70437f6dbb8"


def post_install(self):
    self.install_license("LICENSE")
