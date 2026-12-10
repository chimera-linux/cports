pkgname = "motif"
pkgver = "2.5.2"
pkgrel = 1
build_style = "gnu_configure"
configure_args = [
    "--disable-demos",
    "--disable-tests",
]
hostmakedepends = [
    "automake",
    "byacc",
    "flex",
    "libtool",
    "pkgconf",
]
makedepends = [
    "libjpeg-turbo-devel",
    "libpng-devel",
    "libx11-devel",
    "libxcursor-devel",
    "libxext-devel",
    "libxft-devel",
    "libxmu-devel",
    "libxpm-devel",
    "libxrandr-devel",
    "libxt-devel",
    "xbitmaps",
]
checkdepends = ["check-devel"]
depends = [self.with_pkgver("motif-bitmaps")]
pkgdesc = "GUI toolkit library"
license = "LGPL-2.1-or-later"
url = "https://github.com/thentenaar/motif"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "6698f72e2018eaebb810c8a47345fc8a40a3f945551380ce88a0da6c434a010a"
hardening = ["!int"]
# tests don't build
options = ["!check"]


@split("mwm")
def _(self):
    self.options = ["etcfiles"]
    self.subdesc = "window manager"

    return [
        "etc/X11",
        "cmd:mwm",
        "cmd:xmbind",
    ]


@split("bitmaps")
def _(self):
    self.subdesc = "X bitmaps"
    self.depends += ["xbitmaps"]

    return ["usr/include/X11/bitmaps"]


@split("devel")
def _(self):
    return self.default_devel(extra=["cmd:uil"])
