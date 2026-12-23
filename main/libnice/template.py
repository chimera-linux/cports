pkgname = "libnice"
pkgver = "0.1.24"
pkgrel = 0
build_style = "meson"
configure_args = [
    "-Ddefault_library=shared",
    "-Dcrypto-library=openssl",
    "-Dgtk_doc=disabled",
    "-Dexamples=disabled",
    "-Dintrospection=enabled",
    "-Dtests=enabled",
]
hostmakedepends = ["glib-devel", "gobject-introspection", "meson", "pkgconf"]
makedepends = [
    "glib-devel",
    "gst-plugins-base-devel",
    "gstreamer-devel",
    "openssl4-devel",
]
pkgdesc = "Implementation of the IETF's draft ICE"
license = "LGPL-2.1-or-later"
url = "https://libnice.freedesktop.org"
source = f"{url}/releases/libnice-{pkgver}.tar.gz"
sha256 = "cfb5e8e778534f2f5b3c6f4958a1eb057c6b95c537c0f100817a537cf5d64fcc"
options = ["!cross"]


@split("devel")
def _(self):
    return self.default_devel()
