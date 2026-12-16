pkgname = "modemmanager-qt"
pkgver = "6.33.0"
pkgrel = 0
build_style = "cmake"
make_check_wrapper = ["dbus-run-session"]
hostmakedepends = ["cmake", "extra-cmake-modules", "ninja", "pkgconf"]
makedepends = ["modemmanager-devel", "qt6-qttools-devel"]
checkdepends = ["dbus"]
depends = ["modemmanager"]
pkgdesc = "Qt ModemManager D-Bus API wrapper"
license = "LGPL-2.1-or-later"
url = "https://community.kde.org/Frameworks"
source = f"$(KDE_SITE)/frameworks/{pkgver[: pkgver.rfind('.')]}/modemmanager-qt-{pkgver}.tar.xz"
sha256 = "0e4bb8b89f44f224c7c7795254cf9bfaf5eb54a973014a8564bab624ceb9b2aa"
hardening = ["vis"]


@split("devel")
def _(self):
    self.depends += ["modemmanager-devel"]

    return self.default_devel()
