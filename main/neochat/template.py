pkgname = "neochat"
pkgver = "26.12.0"
pkgrel = 1
build_style = "cmake"
# depends on qthttpserver, which is not packaged
configure_args = ["-DBUILD_TESTING=OFF"]
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "gettext",
    "ninja",
]
makedepends = [
    "cmark-devel",
    "icu-devel",
    "kcolorscheme-devel",
    "kconfig-devel",
    "kcoreaddons-devel",
    "kcrash-devel",
    "kdbusaddons-devel",
    "kdoctools-devel",
    "ki18n-devel",
    "kiconthemes-devel",
    "kio-devel",
    "kirigami-addons-devel",
    "kirigami-app-components-devel",
    "kirigami-devel",
    "kitemmodels-devel",
    "knotifications-devel",
    "kquickcharts-devel",
    "kquickimageeditor-devel",
    "kunifiedpush-devel",
    "kwindowsystem-devel",
    "libquotient-devel",
    "prison-devel",
    "purpose-devel",
    "qcoro-devel",
    "qqc2-desktop-style-devel",
    "qt6-qtbase-devel",
    "qt6-qtdeclarative-devel",
    "qt6-qtlocation-devel",
    "qt6-qtmultimedia-devel",
    "qt6-qtspeech-devel",
    "qt6-qtsvg-devel",
    "qt6-qtwebview-devel",
    "syntax-highlighting-devel",
]
depends = [
    "kirigami-app-components",
    "qt6-qtlocation",
]
pkgdesc = "Matrix client"
license = "GPL-3.0-only"
url = "https://apps.kde.org/neochat"
source = f"$(KDE_SITE)/release-service/{pkgver}/src/neochat-{pkgver}.tar.xz"
sha256 = "61fc4dbcb9334dc34629b2cc4b2b17cbef6d321f694d069c6e6d858a505afbe0"
