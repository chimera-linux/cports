pkgname = "fnott"
pkgver = "1.9.0"
pkgrel = 0
build_style = "meson"
hostmakedepends = [
    "meson",
    "pkgconf",
    "scdoc",
    "wayland-devel",
]
makedepends = [
    "dbus-devel",
    "dinit-chimera",
    "dinit-dbus",
    "fcft-devel",
    "linux-headers",
    "pixman-devel",
    "tllist",
    "turnstile",
    "wayland-devel",
    "wayland-protocols",
]
depends = ["dinit-dbus"]
pkgdesc = "Keyboard driven wayland notification daemon"
license = "MIT"
url = "https://codeberg.org/dnkl/fnott"
source = f"{url}/archive/{pkgver}.tar.gz"
sha256 = "2921afc53fc12aafbe108bcd069e32fc3d4fc2950b25235bceeae27d985c7aa9"
hardening = ["vis", "cfi"]
options = ["etcfiles"]


def post_install(self):
    self.install_license("LICENSE")
    self.install_service(self.files_path / "fnott.user")
