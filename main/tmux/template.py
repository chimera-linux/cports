pkgname = "tmux"
pkgver = "3.8a"
pkgrel = 0
build_style = "gnu_configure"
configure_args = ["--enable-sixel"]
hostmakedepends = ["automake", "byacc", "pkgconf"]
makedepends = ["libevent-devel", "ncurses-devel"]
pkgdesc = "Terminal multiplexer"
license = "ISC"
url = "https://tmux.github.io"
source = f"https://github.com/tmux/tmux/releases/download/{pkgver}/tmux-{pkgver}.tar.gz"
sha256 = "fabf29af2d69e2760f3d07aed912f281907290a25ec4459e31e4b8cff154d0c9"
hardening = ["vis", "cfi"]


def post_install(self):
    self.install_license("COPYING")
