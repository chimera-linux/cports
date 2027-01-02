pkgname = "chimera-secureboot-scripts"
pkgver = "0.0.1"
pkgrel = 0
_commit = "a89e2d2683c52bd73d2e4b99359dd5ac355c3dd7"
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
sha256 = "96137d6f49fcf26bb791f3883c7dd5755c6caebda2ad25caed94474819f5a723"
# no test suite
options = ["!check", "etcfiles"]


def post_install(self):
    self.install_license("LICENSE")
