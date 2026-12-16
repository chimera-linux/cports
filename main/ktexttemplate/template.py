pkgname = "ktexttemplate"
pkgver = "6.33.0"
pkgrel = 0
build_style = "cmake"
hostmakedepends = ["cmake", "extra-cmake-modules", "ninja"]
makedepends = ["qt6-qtdeclarative-devel", "qt6-qttools-devel"]
pkgdesc = "KDE library for text templates"
license = "LGPL-2.1-or-later"
url = "https://community.kde.org/Frameworks"
source = f"$(KDE_SITE)/frameworks/{pkgver[: pkgver.rfind('.')]}/ktexttemplate-{pkgver}.tar.xz"
sha256 = "8611cd8c63fa9ed3654f8d86c3c9952f28137eb6eca072011b2636a94cc1cada"
hardening = ["vis"]


@split("devel")
def _(self):
    self.depends += ["qt6-qtbase-devel"]

    return self.default_devel()
