pkgname = "melonds"
pkgver = "1.1"
pkgrel = 0
build_style = "cmake"
configure_args = ["-DUSE_QT6=ON"]
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "ninja",
    "pkgconf",
]
makedepends = [
    "enet-devel",
    "faad2-devel",
    "libarchive-devel",
    "qt6-qtdeclarative-devel",
    "qt6-qtmultimedia-devel",
    "sdl2-compat-devel",
    "zstd-devel",
]
pkgdesc = "DS emulator"
license = "GPL-3.0-or-later"
url = "https://melonds.kuribo64.net"
source = (
    f"https://github.com/melonDS-emu/melonDS/archive/refs/tags/{pkgver}.tar.gz"
)
sha256 = "61e339bcb18a68a17485973637d972ea628c5624d7e6b8adf6870f895d5e26fd"
