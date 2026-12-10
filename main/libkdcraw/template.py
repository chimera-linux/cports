pkgname = "libkdcraw"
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
    "libraw-devel",
    "qt6-qtbase-devel",
]
pkgdesc = "KDE wrapper around libraw"
license = "GPL-2.0-or-later"
url = "https://invent.kde.org/graphics/libkdcraw"
source = f"$(KDE_SITE)/release-service/{pkgver}/src/libkdcraw-{pkgver}.tar.xz"
sha256 = "eb9fe92552532059e9a571d942ac85179d6a48e61ed6b230cfa566d5db253812"
hardening = ["vis"]


@split("devel")
def _(self):
    return self.default_devel()
