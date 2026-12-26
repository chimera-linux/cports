pkgname = "cargo-update"
pkgver = "22.1.8"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = [
    "curl-devel",
    "libgit2-devel",
    "libssh2-devel",
    "openssl4-devel",
    "rust-std",
]
pkgdesc = "Cargo subcommand for updating installed executables"
license = "MIT"
url = "https://github.com/nabijaczleweli/cargo-update"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "56bbbc1f8591ded2f650b8c33216df1d4cd98122a3103ae41678278e9fa242d2"


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "cargo-install-update"))
    self.install_bin(cargo.target_path(self, "cargo-install-update-config"))
    self.install_license("LICENSE")
