pkgname = "glib-networking"
pkgver = "2.90.1"
pkgrel = 1
build_style = "meson"
configure_args = [
    "-Dgnutls=enabled",
    "-Dopenssl=enabled",
    "-Dlibproxy=enabled",
    "-Dgnome_proxy=enabled",
    "-Ddefault_library=shared",
]
hostmakedepends = ["meson", "pkgconf", "glib-devel", "gettext"]
makedepends = [
    "glib-devel",
    "gnutls-devel",
    "gsettings-desktop-schemas-devel",
    "libproxy-devel",
    "openssl4-devel",
]
depends = ["gsettings-desktop-schemas"]
checkdepends = ["glib"]
pkgdesc = "Network extensions for glib"
license = "LGPL-2.1-or-later"
url = "https://gitlab.gnome.org/GNOME/glib-networking"
source = f"$(GNOME_SITE)/glib-networking/{pkgver[:-2]}/glib-networking-{pkgver}.tar.xz"
sha256 = "ea95636590098355a05e3027579dba1a9a950b05e456b2488ea03d82e4b6c18a"


def post_install(self):
    self.uninstall("usr/lib/systemd")


@split("openssl")
def _(self):
    self.subdesc = "OpenSSL backend"
    # autoinstall if openssl is installed
    self.install_if = [self.parent, "openssl4-libs"]

    return ["usr/lib/gio/modules/libgioopenssl.so"]


@split("gnutls")
def _(self):
    self.subdesc = "GnuTLS backend"
    # autoinstall if gnutls is installed
    self.install_if = [self.parent, "gnutls"]

    return ["usr/lib/gio/modules/libgiognutls.so"]
