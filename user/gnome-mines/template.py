pkgname = "gnome-mines"
pkgver = "50.0"
pkgrel = 0
build_style = "meson"
hostmakedepends = [
    "desktop-file-utils",
    "gettext",
    "itstool",
    "meson",
    "pkgconf",
    "vala",
]
makedepends = [
    "glib-devel",
    "gtk4-devel",
    "libadwaita-devel",
    "libgee-devel",
    "librsvg-devel",
]
pkgdesc = "Clear hidden mines from a minefield"
license = "GPL-3.0-or-later"
url = "https://gitlab.gnome.org/GNOME/gnome-mines"
source = f"{url}/-/archive/{pkgver}.tar.gz"
sha256 = "cdb36334b98db70dc900598f96989e59ec26011d94230a12853e7d181178f55c"
