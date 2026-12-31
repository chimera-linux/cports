pkgname = "libudfread"
pkgver = "1.2.0"
pkgrel = 0
build_style = "meson"
configure_args = ["-Ddefault_library=shared"]
hostmakedepends = ["meson", "pkgconf"]
pkgdesc = "Library for reading UDF-formatted media"
license = "LGPL-2.1-or-later"
url = "https://code.videolan.org/videolan/libudfread"
source = f"https://download.videolan.org/pub/videolan/libudfread/libudfread-{pkgver}.tar.xz"
sha256 = "bb477cbd4cfbfc7787d9d05b71ee5e70430f5cfebf1297497f7e83547958050f"
hardening = ["cfi", "vis"]
# no tests in 1.2.0 (enable when 1.3.0 is released)
options = ["!check"]


@split("devel")
def _(self):
    return self.default_devel()
