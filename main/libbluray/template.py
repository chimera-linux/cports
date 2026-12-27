pkgname = "libbluray"
pkgver = "1.5.0"
pkgrel = 0
build_style = "meson"
configure_args = ["-Ddefault_library=shared"]
hostmakedepends = [
    "apache-ant",
    "java-jdk-openjdk25-default",
    "meson",
    "pkgconf",
]
makedepends = [
    "fontconfig-devel",
    "freetype-devel",
    "libudfread-devel",
    "libxml2-devel",
]
pkgdesc = "Library for Blu-Ray disk playback"
license = "LGPL-2.1-or-later"
url = "https://www.videolan.org/developers/libbluray.html"
source = f"https://download.videolan.org/pub/videolan/libbluray/{pkgver}/libbluray-{pkgver}.tar.xz"
sha256 = "f676408e91a5d321abf8b8d4dfdae36205c297dab5c54c3ec519639025f474a2"
# FIXME: cfi
hardening = ["vis", "!cfi"]
# no tests
options = ["!check"]


@split("devel")
def _(self):
    return self.default_devel()


@split("bdj")
def _(self):
    self.subdesc = "BDJ support"
    self.depends = ["virtual:java-jre!openjdk25-jre"]

    return ["usr/share/java"]


@split("progs")
def _(self):
    return self.default_progs()
