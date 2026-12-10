pkgname = "kweathercore"
pkgver = "26.12.0"
pkgrel = 0
build_style = "cmake"
# needs to get location
make_check_args = ["-E", "locationquerytest"]
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "gettext",
    "ninja",
    "pkgconf",
]
makedepends = [
    "kholidays-devel",
    "ki18n-devel",
    "qt6-qtbase-devel",
    "qt6-qtpositioning-devel",
]
pkgdesc = "KDE Weather library"
license = "LGPL-2.0-or-later"
url = "https://invent.kde.org/libraries/kweathercore"
source = (
    f"$(KDE_SITE)/release-service/{pkgver}/src/kweathercore-{pkgver}.tar.xz"
)
sha256 = "c93183c1df4690381c1aee31b73d8218f236dce2e2819b80269a14f0f55428ad"


@split("devel")
def _(self):
    self.depends += ["qt6-qtbase-devel"]
    return self.default_devel()
