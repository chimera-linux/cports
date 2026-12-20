pkgname = "python-libevdev"
pkgver = "0.13.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatchling",
    "python-installer",
]
depends = ["python", "libevdev"]
checkdepends = ["python-pytest", "libevdev"]
pkgdesc = "Python wrapper around libevdev"
license = "MIT"
url = "https://gitlab.freedesktop.org/libevdev/python-libevdev"
source = f"{url}/-/archive/{pkgver}/python-libevdev-{pkgver}.tar.gz"
sha256 = "2eb3688fc52244330c4837f0e446122b9726da777a3f301fe3b0c73f92202036"


def post_install(self):
    self.install_license("COPYING")
