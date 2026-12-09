pkgname = "sessreg"
pkgver = "1.1.4"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepends = [
    "automake",
    "libtool",
    "pkgconf",
    "xorg-util-macros",
]
makedepends = ["xorgproto"]
pkgdesc = "Manage utmp/wtmp entries for non-init clients"
license = "MIT"
url = "https://xorg.freedesktop.org"
source = f"$(XORG_SITE)/app/sessreg-{pkgver}.tar.gz"
sha256 = "b4ddc9aca858a4a31e871b5e133d4f44317292a0c50683511e6795ecab5561a5"
hardening = ["vis", "cfi"]


def post_install(self):
    self.install_license("COPYING")
