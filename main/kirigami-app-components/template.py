pkgname = "kirigami-app-components"
pkgver = "1.1.1"
pkgrel = 0
build_style = "cmake"
make_check_env = {"QT_QPA_PLATFORM": "offscreen"}
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "gettext",
    "ninja",
    "pkgconf",
]
makedepends = [
    "kconfig-devel",
    "kcoreaddons-devel",
    "kguiaddons-devel",
    "ki18n-devel",
    "kirigami-devel",
    "kitemmodels-devel",
    "qt6-qtdeclarative-devel",
    "qt6-qttools-devel",
]
depends = ["kcoreaddons", "kirigami", "kitemmodels"]
pkgdesc = "Kirigami application components"
license = "LGPL-2.1-or-later"
url = "https://invent.kde.org/libraries/kirigami-app-components"
source = f"$(KDE_SITE)/kirigami-app-components/kirigami-app-components-{pkgver}.tar.xz"
sha256 = "f68f4d082933213d82b805217f2fa0690f51df7d00214ddb873812a60a6b830b"


@split("devel")
def _(self):
    return self.default_devel()
