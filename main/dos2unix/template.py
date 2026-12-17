pkgname = "dos2unix"
pkgver = "7.5.8"
pkgrel = 0
build_style = "makefile"
hostmakedepends = ["pkgconf", "gettext"]
checkdepends = ["perl"]
pkgdesc = "Line ending converter"
license = "BSD-2-Clause"
url = "https://waterlander.net/dos2unix"
source = f"{url}/files/dos2unix-{pkgver}.tar.gz"
sha256 = "2f45beb650f3e84c3b8ae7f284d250c270166d0e1bba5a023e1cc64e1f6c4232"


def post_install(self):
    self.install_license("COPYING.txt")
