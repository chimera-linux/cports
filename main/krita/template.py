pkgname = "krita"
pkgver = "6.0.5.1"
pkgrel = 0
build_style = "cmake"
configure_args = ["-DALLOW_UNSTABLE=QT6", "-DBUILD_WITH_QT6=ON"]
make_check_env = {"QT_QPA_PLATFORM": "offscreen"}
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "gettext",
    "ninja",
    "pkgconf",
    "python",
    "python-sip",
    "wayland-progs",
]
makedepends = [
    "boost-devel",
    "cups-devel",
    "eigen",
    "exiv2-devel",
    "fftw-devel",
    "fontconfig-devel",
    "freetype-devel",
    "fribidi-devel",
    "gsl-devel",
    "harfbuzz-devel",
    "immer",
    "kcolorscheme-devel",
    "kcompletion-devel",
    "kconfig-devel",
    "kcoreaddons-devel",
    "kcrash-devel",
    "kguiaddons-devel",
    "ki18n-devel",
    "kitemviews-devel",
    "kseexpr-devel",
    "kwidgetsaddons-devel",
    "lager",
    "lcms2-devel",
    "libheif-devel",
    "libjxl-devel",
    "libkdcraw-devel",
    "libmypaint-devel",
    "libpng-devel",
    "libtiff-devel",
    "libunibreak-devel",
    "libwebp-devel",
    "libxkbcommon-devel",
    "mesa-devel",
    "mlt-devel",
    "opencolorio-devel",
    "openexr-devel",
    "openjpeg-devel",
    "poppler-devel",
    "python-pyqt6",
    "qt6-qt5compat-devel",
    "qt6-qtbase-devel",
    "qt6-qtbase-private-devel",
    "qt6-qtsvg-devel",
    "quazip-devel",
    "sdl2-compat-devel",
    "wayland-devel",
    "wayland-protocols",
    "xsimd",
    "zlib-ng-compat-devel",
    "zug",
]
pkgdesc = "Digital painting program"
license = "GPL-2.0-or-later"
url = "https://krita.org"
source = f"$(KDE_SITE)/krita/{pkgver[:-2]}/krita-{pkgver}.tar.xz"
sha256 = "1b51add796777b2821de7bab5877aba098ae3eaff78165f7d3f7853a2ee3ef7d"
hardening = ["!int"]
# 1/3 of tests just crash
options = ["!check"]
