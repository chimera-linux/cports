pkgname = "gopass-jsonapi"
pkgver = "1.18.2"
pkgrel = 0
build_style = "go"
hostmakedepends = ["go"]
pkgdesc = "JSON API for gopass"
license = "MIT"
url = "https://www.gopass.pw"
source = f"https://github.com/gopasspw/gopass-jsonapi/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "f1e048abbf77e5edbc8f95194b9290597eba73efa0badd7ce81025c350c083d2"


def post_install(self):
    self.install_license("LICENSE")
