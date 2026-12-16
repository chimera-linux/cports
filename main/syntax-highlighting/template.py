pkgname = "syntax-highlighting"
pkgver = "6.33.0"
pkgrel = 0
build_style = "cmake"
make_check_env = {"QT_QPA_PLATFORM": "offscreen"}
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "ninja",
    "perl",
    "pkgconf",
]
makedepends = [
    "qt6-qtdeclarative-devel",
    "qt6-qttools-devel",
]
pkgdesc = "KDE Syntax highlighting engine for structured text and code"
license = "MIT"
url = "https://community.kde.org/Frameworks"
source = f"$(KDE_SITE)/frameworks/{pkgver[: pkgver.rfind('.')]}/syntax-highlighting-{pkgver}.tar.xz"
sha256 = "1bfcf28c6a6b9db5258dca807f0ba927cfc87701ca5df40c307196822ba6e4de"
hardening = ["vis"]


def post_install(self):
    self.install_license("LICENSES/MIT.txt")


@split("devel")
def _(self):
    return self.default_devel()
