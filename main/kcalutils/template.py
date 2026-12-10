pkgname = "kcalutils"
pkgver = "26.08.3"
pkgrel = 1
build_style = "meta"
pkgdesc = "KDE calendar access library"
license = "LGPL-2.1-or-later"
url = "https://community.kde.org/KDE_PIM"
options = ["empty"]


@split("devel")
def _(self):
    self.options = ["empty"]

    return self.default_devel()
