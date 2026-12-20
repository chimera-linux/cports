pkgname = "python-dbus"
pkgver = "1.5.1"
pkgrel = 0
build_style = "meson"
hostmakedepends = [
    "meson",
    "pkgconf",
    "python-devel",
]
makedepends = ["glib-devel", "dbus-devel", "python-devel"]
checkdepends = ["bash", "dbus"]
depends = ["python"]
pkgdesc = "Python bindings for D-Bus"
license = "MIT"
url = "https://www.freedesktop.org/wiki/Software/DBusBindings"
source = f"https://dbus.freedesktop.org/releases/dbus-python/dbus_python-{pkgver}.tar.gz"
sha256 = "57423cf87d09b7d084f420b55b737fe654c33339b06df77945620d97795c6ac4"


def post_install(self):
    self.install_license("COPYING")


@split("devel")
def _(self):
    self.depends += [self.parent, "python-devel"]

    return self.default_devel()
