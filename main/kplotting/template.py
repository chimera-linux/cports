pkgname = "kplotting"
pkgver = "6.33.0"
pkgrel = 0
build_style = "cmake"
make_check_wrapper = ["wlheadless-run", "--"]
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "ninja",
]
makedepends = [
    "qt6-qtbase-devel",
    "qt6-qttools-devel",
]
checkdepends = ["xwayland-run"]
pkgdesc = "KDE plotting library"
license = "LGPL-2.0-or-later"
url = "https://community.kde.org/Frameworks"
source = f"$(KDE_SITE)/frameworks/{pkgver[: pkgver.rfind('.')]}/kplotting-{pkgver}.tar.xz"
sha256 = "e8f030c0f56ba9884a3e99f6aec4572e5ee874e877ef04fb567eaa14ce03e9d0"


@split("devel")
def _(self):
    self.depends += ["qt6-qtbase-devel"]
    return self.default_devel()
