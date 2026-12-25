pkgname = "xdg-desktop-portal"
pkgver = "1.22.2"
pkgrel = 0
build_style = "meson"
hostmakedepends = [
    "bubblewrap",
    "gettext",
    "glib-devel",
    "meson",
    "pkgconf",
    "python-docutils",
]
makedepends = [
    "flatpak-devel",
    "fuse-devel",
    "gdk-pixbuf-devel",
    "geoclue-devel",
    "gst-plugins-base-devel",
    "json-glib-devel",
    "libportal-devel",
    "pipewire-devel",
]
checkdepends = [
    "bash",
    "dbus",
    "gst-plugins-good",
    "gstreamer",
    "python-dbus",
    "python-dbusmock",
    "python-gobject",
    "python-pytest",
    "umockdev-devel",
]
pkgdesc = "Desktop integration portal"
license = "LGPL-2.1-or-later"
url = "https://github.com/flatpak/xdg-desktop-portal"
source = f"{url}/releases/download/{pkgver}/xdg-desktop-portal-{pkgver}.tar.xz"
sha256 = "f2e13b816eccca84d3986fc4cd7fd64234fdd2a2d13b45f76e6ccde30a257473"


def post_install(self):
    self.uninstall("usr/lib/systemd")
    self.install_file(
        self.files_path / "portals.conf", "usr/share/xdg-desktop-portal"
    )


@split("devel")
def _(self):
    self.depends = [self.parent]
    return self.default_devel()
