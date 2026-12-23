pkgname = "libcloudproviders"
pkgver = "0.4.2"
pkgrel = 0
build_style = "meson"
configure_args = ["-Dintrospection=true", "-Dvapigen=true"]
hostmakedepends = [
    "glib-devel",
    "gobject-introspection",
    "meson",
    "pkgconf",
    "vala-devel",
]
makedepends = ["glib-devel"]
pkgdesc = "DBus API for cloud storage sync clients to expose their services"
license = "LGPL-3.0-or-later"
url = "https://gitlab.gnome.org/World/libcloudproviders"
source = f"{url}/-/archive/{pkgver}/libcloudproviders-{pkgver}.tar.gz"
sha256 = "6cc73d02f5dbac05a1a6d733a0076a3dc0afe7730b4241edba69055e7219e015"


@split("devel")
def _(self):
    return self.default_devel()
