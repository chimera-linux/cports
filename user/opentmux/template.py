pkgname = "opentmux"
pkgver = "0.3"
pkgrel = 0
build_style = "gnu_configure"
configure_args = ["--enable-sixel", "--enable-kitty"]
hostmakedepends = ["automake", "byacc", "pkgconf"]
makedepends = ["libevent-devel", "ncurses-devel"]
provides = ["tmux=3.6a"]
pkgdesc = "Terminal multiplexer, fork of tmux without LLM-code"
license = "ISC"
url = "https://opentmux.codeberg.page/"
source = f"{url}/releases/download/v{pkgver}/opentmux-{pkgver}.tar.gz"
sha256 = "add15d3470e6da3866ed0cfb235f1c1552e99f61c3948623bdea6ec065997a21"
hardening = ["vis", "cfi"]


def post_install(self):
    self.install_license("COPYING")
