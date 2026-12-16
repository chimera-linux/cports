pkgname = "ki18n"
pkgver = "6.33.0"
pkgrel = 0
build_style = "cmake"
# similar tests broken as alpine
make_check_args = ["-E", "(kcatalog|kcountry|klocalizedstring)test"]
make_check_env = {"LC_MESSAGES": "fr_FR.UTF-8"}
hostmakedepends = ["cmake", "extra-cmake-modules", "gettext", "ninja"]
makedepends = ["qt6-qtdeclarative-devel", "qt6-qttools-devel"]
depends = ["iso-codes"]
checkdepends = ["iso-codes-locale", *depends]
pkgdesc = "KDE Gettext-based UI text internationalization"
license = "LGPL-2.0-or-later AND (LGPL-2.1-only OR LGPL-3.0-or-later)"
url = "https://community.kde.org/Frameworks"
source = f"$(KDE_SITE)/frameworks/{pkgver[: pkgver.rfind('.')]}/ki18n-{pkgver}.tar.xz"
sha256 = "fcf97b077d407a0bdc1158412f4a03f91fb4b823e3fe408f6d9814f5597e0fd3"
hardening = ["vis"]


@split("devel")
def _(self):
    self.depends += ["qt6-qtbase-devel"]

    return self.default_devel()
