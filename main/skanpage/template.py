pkgname = "skanpage"
pkgver = "26.12.0"
pkgrel = 0
build_style = "cmake"
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "gettext",
    "ninja",
]
makedepends = [
    "kconfig-devel",
    "kcoreaddons-devel",
    "kcrash-devel",
    "ki18n-devel",
    "kio-devel",
    "kirigami-devel",
    "kquickimageeditor-devel",
    "ksanecore-devel",
    "kxmlgui-devel",
    "leptonica-devel",
    "purpose-devel",
    "qt6-qtbase-devel",
    "qt6-qtdeclarative-devel",
    "qt6-qtwebengine-devel",  # Qt PDF
    "tesseract-devel",
]
pkgdesc = "Scanning utility for images and multi-page documents"
license = "GPL-2.0-only OR GPL-3.0-only"
url = "https://apps.kde.org/skanpage"
source = f"$(KDE_SITE)/release-service/{pkgver}/src/skanpage-{pkgver}.tar.xz"
sha256 = "3171ac6d4222b9eef9911bc7a674fbd5a5b348980ba829f5babd000b2f2065d1"
