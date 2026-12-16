pkgname = "threadweaver"
pkgver = "6.33.0"
pkgrel = 0
build_style = "cmake"
hostmakedepends = ["cmake", "extra-cmake-modules", "ninja"]
makedepends = ["qt6-qttools-devel"]
pkgdesc = "KDE Multithreading helper library"
license = "LGPL-2.1-or-later"
url = "https://community.kde.org/Frameworks"
source = f"$(KDE_SITE)/frameworks/{pkgver[: pkgver.rfind('.')]}/threadweaver-{pkgver}.tar.xz"
sha256 = "3989872f4297de833ef099c9b578e2e801996000aabd75cf10691b2ffcf60315"
hardening = ["vis"]


@split("devel")
def _(self):
    self.depends += ["qt6-qtbase-devel"]

    return self.default_devel()
