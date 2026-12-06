pkgname = "gopass-jsonapi"
pkgver = "1.17.5"
pkgrel = 0
build_style = "go"
hostmakedepends = ["go"]
pkgdesc = "JSON API for gopass"
license = "MIT"
url = "https://www.gopass.pw"
source = f"https://github.com/gopasspw/gopass-jsonapi/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "1c04aa5497c8597a4caa689387ee4e625575ad3db82a1ff89f9d57f75eac1c0a"


def post_install(self):
    self.install_license("LICENSE")
