pkgname = "md4c"
pkgver = "0.6.0"
pkgrel = 0
build_style = "cmake"
hostmakedepends = ["cmake", "ninja", "pkgconf"]
pkgdesc = "Fast CommonMark compliant markdown parser"
license = "MIT"
url = "https://github.com/mity/md4c"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "4d151298125a81da3b2efa2e0eed8bdb7a9318569804e4fa4d7a2375ab83ef70"


def post_install(self):
    self.install_license("LICENSE.md")


@split("devel")
def _(self):
    return self.default_devel()
