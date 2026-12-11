pkgname = "dragon-media-backend"
pkgver = "0.90.1"
pkgrel = 0
build_style = "cmake"
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "gettext",
    "ninja",
    "pkgconf",
]
makedepends = [
    "ffmpeg-devel",
    "flac-devel",
    "kcoreaddons-devel",
    "ki18n-devel",
    "kio-devel",
    "kissfft-devel",
    "libcdio-devel",
    "pipewire-devel",
    "qcoro-devel",
    "qt6-qtbase-devel",
    "qt6-qtdeclarative-devel",
    "sdl3-devel",
]
pkgdesc = "Qt library for desktop music players"
license = "LGPL-2.1-or-later"
url = "https://invent.kde.org/libraries/dragon-media-backend"
source = f"$(KDE_UNSTABLE_SITE)/dragon-media-backend/dragon-media-backend-{pkgver}.tar.xz"
sha256 = "accec83b29d0a55cf4f70de1bc32b3d7d876fe76c033fda94a376e9181c2d9a3"
# most of the meaningful tests fail because they need running audio server etc.
options = ["!check"]


@split("devel")
def _(self):
    return self.default_devel()
