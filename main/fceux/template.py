pkgname = "fceux"
pkgver = "2.8.0"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DGLVND=ON",
    "-DPUBLIC_RELEASE=ON",
]
hostmakedepends = ["cmake", "ninja", "pkgconf"]
makedepends = [
    "ffmpeg-devel",
    "libarchive-devel",
    "libglvnd-devel",
    "lua5.1-devel",
    "minizip-devel",
    "qt6-qtdeclarative-devel",
    "qt6-qttools-devel",
    "sdl2-compat-devel",
]
pkgdesc = "NES/Famicom emulator"
license = "GPL-2.0-or-later"
url = "https://fceux.com"
source = (
    f"https://github.com/TASEmulators/fceux/archive/refs/tags/v{pkgver}.tar.gz"
)
sha256 = "7238f08401751902cac0008886bc7b206a25f76c514348dc4672569aacf14958"
hardening = ["!int"]
options = ["!cross"]


def post_install(self):
    # ???
    self.uninstall("usr/share/fceux/*.chm", glob=True)
    self.uninstall("usr/share/fceux/*.dll", glob=True)
