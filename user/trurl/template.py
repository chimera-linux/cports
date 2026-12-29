pkgname = "trurl"
pkgver = "0.16.2"
pkgrel = 0
build_style = "makefile"
make_check_target = "test"
makedepends = ["curl-devel"]
checkdepends = ["python"]
pkgdesc = "Command line tool for URL parsing and manipulation"
license = "curl"
url = "https://curl.se/trurl"
source = f"{url}/dl/trurl-{pkgver}.tar.gz"
sha256 = "b07ef059eb1655a88bf964046a6c7205613b04492c510c8ec87528e2d12d616f"
hardening = ["vis", "cfi"]


def post_install(self):
    self.install_license("COPYING")
