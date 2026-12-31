pkgname = "wlr-randr"
pkgver = "0.5.0"
pkgrel = 0
build_style = "meson"
hostmakedepends = [
    "meson",
    "pkgconf",
    "wayland-progs",
]
makedepends = [
    "wayland-devel",
]
pkgdesc = "Utility to manage outputs of wlroots compositors"
license = "MIT"
url = "https://gitlab.freedesktop.org/emersion"
source = (
    f"{url}/wlr-randr/-/releases/v{pkgver}/downloads/wlr-randr-{pkgver}.tar.gz"
)
sha256 = "a64b6eb296d1c75af098fa2d229f9aaf3ceae45eeff24056930bd4bc613c6a5e"


def post_install(self):
    self.install_license("LICENSE")
