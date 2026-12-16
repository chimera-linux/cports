pkgname = "knighttime"
pkgver = "6.8.4"
pkgrel = 0
build_style = "cmake"
hostmakedepends = ["cmake", "extra-cmake-modules", "gettext", "ninja"]
makedepends = [
    "kconfig-devel",
    "kcoreaddons-devel",
    "kdbusaddons-devel",
    "kholidays-devel",
    "ki18n-devel",
    "qt6-qtbase-devel",
    "qt6-qtpositioning-devel",
]
pkgdesc = "KDE helpers for scheduling the dark-light cycle"
license = "LGPL-2.1-or-later"
url = "https://invent.kde.org/plasma/knighttime"
source = f"$(KDE_SITE)/plasma/{pkgver}/knighttime-{pkgver}.tar.xz"
sha256 = "4a18703f9957bf451d0729bfd5d58eef1fe9f09c79003f59201db6f8a249bd73"
hardening = ["vis"]


def post_install(self):
    self.uninstall("usr/lib/systemd/user")


@split("devel")
def _(self):
    return self.default_devel()
