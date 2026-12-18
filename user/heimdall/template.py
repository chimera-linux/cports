pkgname = "heimdall"
pkgver = "2.2.2"
pkgrel = 0
build_style = "cmake"
hostmakedepends = ["cmake", "ninja", "pkgconf"]
makedepends = ["libusb-devel", "qt6-qtbase-devel"]
pkgdesc = "Flash firmware (aka ROMs) onto Samsung mobile devices"
license = "MIT"
url = "https://git.sr.ht/~grimler/Heimdall"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "7d01dd8bf9c2f93ea016ae8b059110c50cea49e78670e8a1333ebd5899cdaaa3"


def post_install(self):
    self.install_license("LICENSE")


@split("frontend")
def _(self):
    self.depends = [self.parent]
    self.subdesc = "frontend"
    return ["cmd:heimdall-frontend"]
