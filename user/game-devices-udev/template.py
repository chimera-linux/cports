pkgname = "game-devices-udev"
pkgver = "1.1"
pkgrel = 0
build_style = "meson"
hostmakedepends = ["meson"]
pkgdesc = "Miscellaneous udev rules for game devices"
license = "MIT"
url = "https://codeberg.org/fabiscafe/game-devices-udev"
source = f"{url}/archive/{pkgver}.tar.gz"
sha256 = "56527bb4f6f33563c8879f0ba140a9baacf282bf6481b22737b04998dbe7f7af"


def post_install(self):
    self.install_license("LICENSE")
