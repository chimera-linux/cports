pkgname = "solaar"
pkgver = "1.1.20"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = [
    "python-dbus",
    "python-evdev",
    "python-gobject",
    "python-psutil",
    "python-pyudev",
    "python-pyyaml",
    "python-typing_extensions",
    "python-xlib",
]
pkgdesc = "Device manager for Logitech devices"
license = "GPL-2.0-or-later"
url = "https://pwr-solaar.github.io/Solaar"
source = (
    f"https://github.com/pwr-Solaar/Solaar/archive/refs/tags/{pkgver}.tar.gz"
)
sha256 = "faf3e1bf86a97766c1c0ad443cd4272bf23a77f5a2555c796e6d80e535cc7aeb"
# no tests
options = ["!check"]
