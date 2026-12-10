pkgname = "kamoso"
pkgver = "26.12.0"
pkgrel = 0
build_style = "cmake"
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "gettext",
    "ninja",
    "pkgconf",
]
makedepends = [
    "gst-plugins-base-devel",
    "gstreamer-devel",
    "kconfig-devel",
    "kdoctools-devel",
    "ki18n-devel",
    "kio-devel",
    "kirigami-devel",
    "knotifications-devel",
    "purpose-devel",
    "qt6-qtbase-devel",
    "qt6-qtdeclarative-devel",
]
depends = ["gst-plugins-good", "gst-plugins-good-qt6"]
pkgdesc = "KDE camera app"
license = "GPL-2.0-or-later"
url = "https://apps.kde.org/kamoso"
source = f"$(KDE_SITE)/release-service/{pkgver}/src/kamoso-{pkgver}.tar.xz"
sha256 = "d18c7bf67016a8dbeb399d6819d995283e6114b7ea0c2fb5b3c2d30ddc3a442f"
