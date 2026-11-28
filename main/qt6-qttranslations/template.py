pkgname = "qt6-qttranslations"
pkgver = "6.12.1"
pkgrel = 0
build_style = "cmake"
hostmakedepends = [
    "cmake",
    "ninja",
    "qt6-qttools",
]
makedepends = ["qt6-qttools-devel"]
pkgdesc = "Qt6 translations component"
license = (
    "LGPL-2.1-only AND LGPL-3.0-only AND GPL-3.0-only WITH Qt-GPL-exception-1.0"
)
url = "https://www.qt.io"
source = f"https://download.qt.io/official_releases/qt/{pkgver[:-2]}/{pkgver}/submodules/qttranslations-everywhere-src-{pkgver}.tar.xz"
sha256 = "5d537a0b849df9a0586fb20435ce232bc3e21e95025134f6ea8f5cc19622158a"
# locale files belong here
options = ["!autosplit"]
