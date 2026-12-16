pkgname = "karchive"
pkgver = "6.33.0"
pkgrel = 0
build_style = "cmake"
# fails with zlib-ng equality on comp data
make_check_args = ["-E", "kfiltertest"]
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "ninja",
    "pkgconf",
]
makedepends = [
    "bzip2-devel",
    "openssl4-devel",
    "qt6-qtbase-devel",
    "qt6-qttools-devel",
    "xz-devel",
    "zlib-ng-compat-devel",
    "zstd-devel",
]
pkgdesc = "Qt6 addon providing access to numerous types of archives"
license = "LGPL-2.0-or-later AND LGPL-2.1-or-later"
url = "https://develop.kde.org/docs/features/karchive"
source = f"$(KDE_SITE)/frameworks/{pkgver[: pkgver.rfind('.')]}/karchive-{pkgver}.tar.xz"
sha256 = "0d084f20f3977f3cb94aa2cceb49204178fe65bd273ac0339e784b66cec5ef59"
hardening = ["vis"]


@split("devel")
def _(self):
    self.depends += ["qt6-qtbase-devel"]
    return self.default_devel()
