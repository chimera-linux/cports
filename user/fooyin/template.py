pkgname = "fooyin"
pkgver = "0.16.2"
pkgrel = 1
build_style = "cmake"
configure_args = ["-DBUILD_ALSA=OFF"]
make_check_env = {"QT_QPA_PLATFORM": "offscreen"}
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
    "qt6-qttools",
]
makedepends = [
    "ffmpeg-devel",
    "flac-devel",
    "icu-devel",
    "kdsingleapplication-devel",
    "libarchive-devel",
    "libcdio-devel",
    "libcdio-paranoia-devel",
    "libebur128-devel",
    "libgme-devel",
    "libopenmpt-devel",
    "libsndfile-devel",
    "libvorbis-devel",
    "mpg123-devel",
    "opusfile-devel",
    "pipewire-devel",
    "pipewire-jack-devel",
    "qcoro-devel",
    "qt6-qtbase-devel",
    "qt6-qtimageformats-devel",
    "qt6-qtsvg-devel",
    "qt6-qttools-devel",
    "soundtouch-devel",
    "soxr-devel",
    "taglib-devel",
    "zlib-ng-compat-devel",
]
pkgdesc = "Customisable music player"
license = "GPL-3.0-or-later"
url = "https://fooyin.org"
source = f"https://github.com/fooyin/fooyin/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "4b27dde2e12ba1be89cdfda5a3481983b7ffe39556ed7e3aa4f89c815530e482"
