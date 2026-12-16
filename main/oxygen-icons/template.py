pkgname = "oxygen-icons"
pkgver = "6.33.0"
pkgrel = 0
build_style = "cmake"
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "ninja",
    "pkgconf",
]
makedepends = [
    "qt6-qtbase-devel",
]
checkdepends = [
    "fdupes",
]
pkgdesc = "Oxygen icon themes"
license = "GPL-2.0-or-later"
url = "https://community.kde.org/Frameworks"
source = f"$(KDE_SITE)/frameworks/{pkgver[: pkgver.rfind('.')]}/oxygen-icons-{pkgver}.tar.xz"
sha256 = "420242cf255cd7e0bfbdc78abdbb63ecc14c36aa16d9c3241968ac10803ddb91"


def post_extract(self):
    # wrong copies that break icon cache gen
    self.rm("simbolicActions/22x22/actions/go-first copy.svg")
    self.rm("simbolicActions/24x24/actions/go-first copy.svg")
    self.rm("simbolicActions/48x48/actions/go-first copy.svg")
