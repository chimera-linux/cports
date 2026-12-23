pkgname = "libdecor"
pkgver = "0.2.5"
pkgrel = 0
build_style = "meson"
configure_args = [
    "-Ddemo=false",
    "-Ddbus=enabled",
]
hostmakedepends = ["meson", "pkgconf", "wayland-progs"]
makedepends = [
    "dbus-devel",
    "gtk+3-devel",
    "linux-headers",
    "pango-devel",
    "wayland-devel",
    "wayland-protocols",
]
pkgdesc = "Decorations library for Wayland clients"
license = "MIT"
url = "https://gitlab.freedesktop.org/libdecor/libdecor"
source = f"{url}/-/archive/{pkgver}/libdecor-{pkgver}.tar.gz"
sha256 = "39c109a9a7eae943ba34d18a282c447d5729f9c486c8bc05ea305e4acd341522"


def post_install(self):
    self.install_license("LICENSE")


@split("devel")
def _(self):
    return self.default_devel()
