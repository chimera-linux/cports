pkgname = "oxygen-sounds"
pkgver = "6.8.4"
pkgrel = 0
build_style = "cmake"
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "ninja",
    "pkgconf",
]
makedepends = [
    "qt6-qtdeclarative-devel",
]
pkgdesc = "Oxygen sound theme for Plasma"
license = "BSD-2-Clause"
url = "https://invent.kde.org/plasma/oxygen-sounds"
source = f"$(KDE_SITE)/plasma/{pkgver}/oxygen-sounds-{pkgver}.tar.xz"
sha256 = "158afc279cc4980901bbf0eeb6c6b4ef52bb942a8b34f76701d82bccf7da7d07"


def post_install(self):
    self.install_license("LICENSES/BSD-2-Clause.txt")
