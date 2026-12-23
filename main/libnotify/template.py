pkgname = "libnotify"
pkgver = "0.8.9"
pkgrel = 0
build_style = "meson"
configure_args = [
    "-Dintrospection=enabled",
    "-Ddocbook_docs=disabled",
    "-Dgtk_doc=false",
]
make_check_wrapper = [
    "dbus-run-session",
    "--",
    "wlheadless-run",
    "--",
]
hostmakedepends = [
    "docbook-xsl",
    "glib-devel",
    "gobject-introspection",
    "libxslt-progs",
    "meson",
    "pkgconf",
]
makedepends = [
    "gdk-pixbuf-devel",
    "glib-devel",
    "gtk+3-devel",
    "gtk4-devel",
    "libpng-devel",
]
checkdepends = ["xwayland-run", "dbus"]
pkgdesc = "Desktop notification library"
license = "LGPL-2.1-or-later"
url = "https://gitlab.gnome.org/GNOME/libnotify"
source = f"$(GNOME_SITE)/libnotify/{pkgver[:-2]}/libnotify-{pkgver}.tar.xz"
sha256 = "c906bb084027ea512f94a60fbfc0cc8d4f17e4b4d525bed370d07a6d8714c923"
# cross: introspection
# check: cycle with xwayland-run
options = ["!cross", "!check"]


@split("devel")
def _(self):
    return self.default_devel()
