pkgname = "fribidi"
pkgver = "1.0.18"
pkgrel = 0
build_style = "meson"
configure_args = ["-Ddocs=false"]
hostmakedepends = ["meson", "pkgconf"]
pkgdesc = "Free implementation of the Unicode Bidirectional Algorithm"
license = "LGPL-2.1-or-later"
url = "https://github.com/fribidi/fribidi"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "01f15887e32a9d84503121e2da031f166ac07ca8e0c350aef2dbbeaad0f75b1d"


@split("devel")
def _(self):
    return self.default_devel()
