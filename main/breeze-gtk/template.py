pkgname = "breeze-gtk"
pkgver = "6.8.4"
pkgrel = 0
build_style = "cmake"
hostmakedepends = [
    "breeze",
    "cmake",
    "extra-cmake-modules",
    "gettext",
    "ninja",
    "python-cairo",
    "sassc",
]
makedepends = ["breeze-devel", "qt6-qtbase-devel"]
pkgdesc = "KDE Breeze widget theme for GTK"
license = "CC0-1.0"
url = "https://invent.kde.org/plasma/breeze-gtk"
source = f"$(KDE_SITE)/plasma/{pkgver}/breeze-gtk-{pkgver}.tar.xz"
sha256 = "1b5fbce74f5f651fd837a6cca390a406f7f794e3200d7980ab575b61cb79ea60"


def post_install(self):
    self.install_license("LICENSES/CC0-1.0.txt")
