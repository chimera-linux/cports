pkgname = "kunifiedpush"
pkgver = "26.12.0"
pkgrel = 0
build_style = "cmake"
make_check_args = ["-E", "multiconnectortest"]
make_check_wrapper = ["dbus-run-session", "--"]
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "gettext",
    "ninja",
    "pkgconf",
]
makedepends = [
    "kcmutils-devel",
    "kcoreaddons-devel",
    "kcrash-devel",
    "ki18n-devel",
    "kservice-devel",
    "openssl3-devel",
    "qt6-qtbase-devel",
    "qt6-qtwebsockets-devel",
    "solid-devel",
]
checkdepends = ["dbus"]
pkgdesc = "KDE library for push notifications"
license = "LGPL-2.0-or-later"
url = "https://invent.kde.org/libraries/kunifiedpush"
source = (
    f"$(KDE_SITE)/release-service/{pkgver}/src/kunifiedpush-{pkgver}.tar.xz"
)
sha256 = "d882e16ee5cf6dadacb089cb503a517c6c3b2975a95c5141bb3a03ba6bdf94e1"
options = ["etcfiles"]


def post_install(self):
    self.uninstall("usr/lib/systemd/user")


@split("devel")
def _(self):
    self.depends += ["qt6-qtbase-devel"]
    return self.default_devel()
