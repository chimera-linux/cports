pkgname = "terminator"
pkgver = "2.1.6"
pkgrel = 1
build_style = "python_pep517"
make_check_target = "tests"
make_check_wrapper = ["xvfb-run"]
hostmakedepends = [
    "gettext",
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
checkdepends = [
    "gobject-introspection",
    "python-cairo",
    "python-configobj",
    "python-gobject",
    "python-psutil",
    "python-pytest",
    "vte-gtk3",
    "xserver-xorg-xvfb",
]
depends = [
    "gsettings-desktop-schemas",
    "libkeybinder3",
    "libnotify",
    "pango",
    "python-configobj",
    "python-dbus",
    "python-gobject",
    "python-psutil",
    "vte-gtk3",
]
pkgdesc = "Tiling terminal emulator application"
license = "GPL-2.0-only"
url = "https://gnome-terminator.org"
source = f"https://github.com/gnome-terminator/terminator/releases/download/v{pkgver}/terminator-{pkgver}.tar.gz"
sha256 = "649f46163321230ebf3322afa93478238bd033b011ac3cb37f36ba6d2590ccfa"
hardening = ["vis"]
# testsuite fails within container and xvfb
# FIXME lintpixmaps
options = ["!check", "!lintpixmaps"]
