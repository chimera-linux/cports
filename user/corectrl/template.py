pkgname = "corectrl"
pkgver = "1.5.3"
pkgrel = 0
build_style = "cmake"
# needs https://github.com/rollbear/trompeloeil
configure_args = ["-DBUILD_TESTING=OFF"]
hostmakedepends = ["cmake", "ninja", "pkgconf", "qt6-qtbase", "qt6-qttools"]
makedepends = [
    "botan-devel",
    "bzip2-devel",
    "dbus-devel",
    "fmt-devel",
    "polkit-devel",
    "pugixml-devel",
    "qt6-qt5compat-devel",
    "qt6-qtcharts-devel",
    "qt6-qtdeclarative-devel",
    "qt6-qtsvg-devel",
    "qt6-qttools-devel",
    "quazip-devel",
    "spdlog-devel",
    "zlib-ng-compat-devel",
]
checkdepends = ["catch2-devel"]
depends = ["cmd:glxinfo!mesa-demos", "qt6-qtsvg"]
pkgdesc = "Hardware control application"
license = "GPL-3.0-or-later"
url = "https://gitlab.com/corectrl/corectrl"
source = f"{url}/-/archive/v{pkgver}/corectrl-v{pkgver}.tar.gz"
sha256 = "f50c12a4525c8c7c1dd52624c84c26f9b18739590f34ab5cef03f9d331e707fc"
# missing checkdepends
options = ["!check"]
