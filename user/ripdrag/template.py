pkgname = "ripdrag"
pkgver = "0.4.14"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = [
    "gtk4-devel",
    "rust-std",
]
pkgdesc = "Drag and drop utilty"
license = "GPL-3.0-only"
url = "https://github.com/nik012003/ripdrag"
source = [f"{url}/archive/refs/tags/v{pkgver}.tar.gz"]
sha256 = ["476e4ed480d4eb653c8e764240ccc4b14706c3be8cbfd72975684f090d578e28"]
