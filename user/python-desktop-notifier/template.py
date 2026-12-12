pkgname = "python-desktop-notifier"
pkgver = "6.3.0"
pkgrel = 0
build_style = "python_pep517"
make_check_wrapper = ["dbus-run-session"]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = [
    "python-bidict",
    "python-dbus-fast",
    "python-immutabledict",
    "python-packaging",
]
checkdepends = ["dbus", "python-pytest-asyncio", *depends]
pkgdesc = "Cross-platform desktop notification library"
license = "MIT"
url = "https://pypi.org/project/desktop-notifier"
source = f"https://github.com/samschott/desktop-notifier/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "32fa69e120c3713051859faec6ed425a34e4f3deabfb93a8bf3c3bcd12c78bef"
# no org.freedesktop.Notifications in chroot
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
