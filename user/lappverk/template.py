pkgname = "lappverk"
pkgver = "0.1.0"
pkgrel = 1
build_style = "cargo"
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = [
    "libgit2-devel",
    "openssl4-devel",
    "rust-std",
]
pkgdesc = "Tool for modifying other people's software"
license = "Apache-2.0"
url = "https://codeberg.org/natkr/lappverk"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "2204079b632d4832dcda42f796a49515b1b7cb68005551f65d8f2522852ac8d7"


def pre_prepare(self):
    # openssl 4
    self.do(
        "cargo",
        "update",
        "--package",
        "openssl-sys",
        "--precise",
        "0.9.118",
        allow_network=True,
    )


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "lappverk"))
