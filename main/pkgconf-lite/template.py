pkgname = "pkgconf-lite"
pkgver = "3.0.11"
pkgrel = 1
build_style = "makefile"
make_build_args = [
    "-f",
    "Makefile.lite",
    "PKG_DEFAULT_PATH=/usr/lib/pkgconfig:/usr/share/pkgconfig",
    "SYSTEM_INCLUDEDIR=/usr/include",
    "SYSTEM_LIBDIR=/usr/lib",
]
make_install_args = ["-f", "Makefile.lite"]
make_check_target = "check"
make_check_args = [*make_build_args]
# low priority
provides = ["cmd:pkgconf=0", "cmd:pkg-config=0"]
pkgdesc = "Stripped down pkgconf for bootstrapping"
license = "MIT"
url = "http://pkgconf.org"
# distributed tarballs have no Makefile.lite
source = f"https://github.com/pkgconf/pkgconf/archive/refs/tags/pkgconf-{pkgver}.tar.gz"
sha256 = "d2c8a0965d5b80dcc454cc999ad5edb8bfbc4d8e65cde7a6f19a5cb7ecaf3377"
hardening = ["!vis", "!cfi"]
options = ["bootstrap", "!scancmd"]


def install(self):
    self.install_license("COPYING")
    self.install_bin("pkgconf-lite", name="pkgconf")
    self.install_link("usr/bin/pkg-config", "pkgconf")
    self.install_file("pkg.m4", "usr/share/aclocal")
