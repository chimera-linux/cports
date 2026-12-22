pkgname = "sdl2-compat"
pkgver = "2.32.76"
pkgrel = 0
build_style = "cmake"
hostmakedepends = ["cmake", "ninja", "pkgconf"]
makedepends = ["sdl3-devel"]
renames = ["sdl2", "sdl"]
dynamic_shlibs = ["libSDL3.so.0"]
pkgdesc = "Compatibility layer for SDL 2"
license = "Zlib"
url = "https://github.com/libsdl-org/sdl2-compat"
source = f"{url}/releases/download/release-{pkgver}/sdl2-compat-{pkgver}.tar.gz"
sha256 = "36494b2094f0db24abdc8881c00ac584dc2e2b610d32cb2ffcd6aeac61eea936"


@split("devel-static")
def _(self):
    self.subdesc = "static libraries"

    return ["usr/lib/*.a"]


@split("devel")
def _(self):
    # pull in expected makedepends for stuff
    self.depends += [self.with_pkgver("sdl2-compat-devel-static"), "sdl3-devel"]
    self.renames = ["sdl2-devel", "sdl-devel"]

    return self.default_devel()
