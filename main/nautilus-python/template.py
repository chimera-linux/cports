pkgname = "nautilus-python"
pkgver = "4.2.0"
pkgrel = 1
build_style = "meson"
hostmakedepends = [
    "meson",
    "pkgconf",
]
makedepends = [
    "glib-devel",
    "nautilus-devel",
    "python-devel",
    "python-gobject-devel",
]
depends = [
    "python-gobject",
]
pkgdesc = "Python plugin support for Nautilus"
license = "GPL-2.0-or-later"
url = "https://gitlab.gnome.org/GNOME/nautilus-python"
source = f"{url}/-/archive/{pkgver}/nautilus-python-{pkgver}.tar.gz"
sha256 = "6ed54c7e4160ae1b04d2016d69e0a5be1bb45102cf4a4f31962deaa979758dfc"
