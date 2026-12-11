pkgname = "worker"
pkgver = "6.0.0"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepends = ["automake", "libtool", "pkgconf"]
makedepends = [
    "dbus-devel",
    "file-devel",
    "libxft-devel",
    "libxinerama-devel",
    "lua5.4-devel",
    "openssl4-devel",
]
pkgdesc = "Worker file manager"
license = "GPL-2.0-or-later"
url = "http://www.boomerangsworld.de/cms/worker/index.html"
source = (
    f"http://www.boomerangsworld.de/cms/worker/downloads/worker-{pkgver}.tar.gz"
)
sha256 = "5023f57a7a14c3cf69ba7775fbf1ee364b4d3d3832861dec8b252063e4625530"
hardening = ["cfi", "vis"]
# no tests
# FIXME lintpixmaps
options = ["!check", "!lintpixmaps"]
