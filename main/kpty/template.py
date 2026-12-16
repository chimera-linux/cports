pkgname = "kpty"
pkgver = "6.33.0"
pkgrel = 0
build_style = "cmake"
hostmakedepends = ["cmake", "extra-cmake-modules", "gettext", "ninja"]
makedepends = ["kcoreaddons-devel", "ki18n-devel", "qt6-qttools-devel"]
pkgdesc = "KDE Interface to pseudo terminal devices"
license = "LGPL-2.1-or-later"
url = "https://community.kde.org/Frameworks"
source = (
    f"$(KDE_SITE)/frameworks/{pkgver[: pkgver.rfind('.')]}/kpty-{pkgver}.tar.xz"
)
sha256 = "1c444a01dbfad70f8ad8ebc016ea1fe53b1fc90c7447a7825186d25e61ce188e"
hardening = ["vis"]


@split("devel")
def _(self):
    return self.default_devel()
