pkgname = "mythes"
pkgver = "1.2.7"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepends = ["pkgconf", "automake", "libtool"]
makedepends = ["hunspell-devel"]
pkgdesc = "Simple thesaurus that uses structured text data"
license = "BSD-3-Clause"
url = "https://hunspell.github.io"
source = f"https://github.com/hunspell/mythes/releases/download/v{pkgver}/mythes-{pkgver}.tar.xz"
sha256 = "861af73ad57ee240647a79a64e31f214de6d63ea53e406d2d4c1f730706dd921"


def post_extract(self):
    # autoreconf needs it
    (self.cwd / "NEWS").touch()


def post_install(self):
    self.install_license("COPYING")


@split("devel")
def _(self):
    return self.default_devel()
