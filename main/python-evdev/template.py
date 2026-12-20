pkgname = "python-evdev"
pkgver = "2.0.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
makedepends = ["python-devel", "linux-headers"]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Python bindings for evdev"
license = "BSD-3-Clause"
url = "https://github.com/gvalkov/python-evdev"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "44ba9e56229cf7c3d7d5276229afefd54cc8fc7bca512947dcadda6155f25854"
# tests want /dev/uinput
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
