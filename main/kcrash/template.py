pkgname = "kcrash"
pkgver = "6.33.0"
pkgrel = 0
build_style = "cmake"
make_check_env = {"QT_QPA_PLATFORM": "offscreen"}
hostmakedepends = ["cmake", "extra-cmake-modules", "ninja"]
makedepends = ["kcoreaddons-devel", "qt6-qttools-devel"]
pkgdesc = "KDE Graceful handling of application crashes"
license = "LGPL-2.1-or-later"
url = "https://community.kde.org/Frameworks"
source = f"$(KDE_SITE)/frameworks/{pkgver[: pkgver.rfind('.')]}/kcrash-{pkgver}.tar.xz"
sha256 = "4ce5e146185f01044cc31b3b06ad7b1c3e089e06f06cdd2de2ee79264c769559"
hardening = ["vis"]
# fails starting with 6.6
options = ["!check"]


@split("devel")
def _(self):
    return self.default_devel()
