pkgname = "kcalendarcore"
pkgver = "6.33.0"
pkgrel = 0
build_style = "cmake"
configure_args = ["-DBUILD_PYTHON_BINDINGS=OFF"]
make_check_wrapper = ["wlheadless-run", "--"]
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "gettext",
    "ninja",
    "pkgconf",
]
makedepends = ["libical-devel", "qt6-qtdeclarative-devel", "qt6-qttools-devel"]
checkdepends = ["perl", "xwayland-run"]
pkgdesc = "KDE calendar access library"
license = "LGPL-2.0-or-later"
url = "https://community.kde.org/Frameworks"
source = f"$(KDE_SITE)/frameworks/{pkgver[: pkgver.rfind('.')]}/kcalendarcore-{pkgver}.tar.xz"
sha256 = "8fc76e645d7d6c3d678972b58051ddf5fa56acb40402e47e0760744e0740dd40"
# a ton of failures due to different sort order and whatnot
options = ["!check"]


@split("devel")
def _(self):
    return self.default_devel()
