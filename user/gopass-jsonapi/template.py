pkgname = "gopass-jsonapi"
pkgver = "1.17.8"
pkgrel = 0
build_style = "go"
hostmakedepends = ["go"]
pkgdesc = "JSON API for gopass"
license = "MIT"
url = "https://www.gopass.pw"
source = f"https://github.com/gopasspw/gopass-jsonapi/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "07804549524d0fc19cd9bb705733494048d6af85514bfba83bdf456ad49daacb"


def post_install(self):
    self.install_license("LICENSE")
