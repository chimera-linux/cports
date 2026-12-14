pkgname = "listenbrainz-mpd"
pkgver = "2.6.1"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = ["openssl4-devel", "rust-std", "sqlite-devel"]
pkgdesc = "ListenBrainz submission client for MPD"
license = "AGPL-3.0-only"
url = "https://codeberg.org/elomatreb/listenbrainz-mpd"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "f97cc1685c237c5e448d4155114af41ef2e52071198d5dd277a1be1d6af9bbbf"
# no tests
options = ["!check"]


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "listenbrainz-mpd"))
    self.install_license("LICENSE.txt")
