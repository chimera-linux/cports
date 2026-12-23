pkgname = "libgme"
pkgver = "0.6.6"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DENABLE_UBSAN=OFF",
]
hostmakedepends = ["cmake", "ninja", "pkgconf"]
makedepends = ["zlib-ng-compat-devel", "sdl2-compat-devel"]
pkgdesc = "Video game music file emulation/playback library"
license = "LGPL-2.1-or-later"
url = "https://github.com/libgme/game-music-emu"
source = f"{url}/releases/download/{pkgver}/libgme-{pkgver}-src.tar.gz"
sha256 = "e24407e28b0f9cff49fe725c9b5f71c0d6afd85176e907a3413188dc8dc142b7"
hardening = ["!vis", "!cfi"]
# no test target
options = ["!check"]

if self.profile.endian == "big":
    tool_flags = {"CXXFLAGS": ["-DMSB_FIRST=1"]}
else:
    tool_flags = {"CXXFLAGS": ["-DLSB_FIRST=1"]}


@split("devel")
def _(self):
    return self.default_devel()
