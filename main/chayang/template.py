pkgname = "chayang"
pkgver = "0.1.0"
pkgrel = 2
build_style = "meson"
hostmakedepends = [
    "meson",
    "pkgconf",
    "wayland-devel",
]
makedepends = [
    "wayland-devel",
    "wayland-protocols",
]
pkgdesc = "Gradually dim the screen"
license = "MIT"
url = "https://gitlab.freedesktop.org/emersion/chayang"
source = f"{url}/-/releases/v{pkgver}/downloads/chayang-{pkgver}.tar.gz"
sha256 = "717c3243a0b7dbef3a141d06b286485fc7b75921bc4f7a555f5414ca45993b3a"
hardening = ["vis", "cfi"]


def post_install(self):
    self.install_license("LICENSE")
