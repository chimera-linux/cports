pkgname = "dinit-dbus"
pkgver = "0_git20261203"
pkgrel = 0
_gitrev = "830c399fa1327bf7b2eb314f62bc6d62316062c4"
build_style = "meson"
hostmakedepends = ["meson", "pkgconf"]
makedepends = ["dinit-chimera", "dbus-devel", "libdinitctl-devel"]
checkdepends = ["dbus"]
depends = ["dbus"]
replaces = ["dbus-dinit<1.14.10-r14"]
pkgdesc = "DBus interface to dinit"
license = "BSD-2-Clause"
url = "https://github.com/chimera-linux/dinit-dbus"
source = f"{url}/archive/{_gitrev}.tar.gz"
sha256 = "ef8158388b9bc33550f1740ae74b7b0d6a249c9e73040811629c005431bca61e"


def post_install(self):
    self.install_license("COPYING.md")
    self.install_service(self.files_path / "dbus")
    self.install_service(self.files_path / "dbus.user")
    self.install_service(self.files_path / "dinit-dbus")
    self.install_service(self.files_path / "dinit-dbus.user")
