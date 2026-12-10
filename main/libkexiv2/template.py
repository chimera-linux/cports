pkgname = "libkexiv2"
pkgver = "26.12.0"
pkgrel = 0
build_style = "cmake"
configure_args = [
    # manual test bins
    "-DBUILD_TESTING=OFF",
    "-DQT_MAJOR_VERSION=6",
]
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "gettext",
    "ninja",
    "pkgconf",
]
makedepends = [
    "exiv2-devel",
    "qt6-qtbase-devel",
]
pkgdesc = "KDE wrapper around exiv2"
license = "GPL-2.0-or-later"
url = "https://invent.kde.org/graphics/libkexiv2"
source = f"$(KDE_SITE)/release-service/{pkgver}/src/libkexiv2-{pkgver}.tar.xz"
sha256 = "538b1c48faa05aa0c2d5775c95e39399963f7f76e4109396302aa49ef9414b95"
hardening = ["vis"]


@split("devel")
def _(self):
    return self.default_devel()
