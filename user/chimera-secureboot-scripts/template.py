pkgname = "chimera-secureboot-scripts"
pkgver = "0.0.1"
pkgrel = 0
_commit = "2760814b2237fa76300353e6c545e4ff11ff4364"
build_style = "meson"
hostmakedepends = ["meson"]
depends = [
    "chimerautils",
    "efibootmgr",
    "mokutil",
    "openssl4",
    "shim-fedora",
    "systemd-boot-efi",
    "systemd-boot-ukify",
    "systemd-sbsign",
]
pkgdesc = "Scripts to enable secureboot on Chimera"
license = "BSD-2-Clause"
url = "https://codeberg.org/natthias/chimera-secureboot-scripts"
source = f"{url}/archive/{_commit}.tar.gz"
sha256 = "7d838af041ce2316b4362f64902b139f1c5b01affb50170c8cb5a1a1afa4ed0f"
# no test suite
options = ["!check", "etcfiles"]


def post_install(self):
    self.install_license("LICENSE")
