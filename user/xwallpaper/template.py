pkgname = "xwallpaper"
pkgver = "0.7.7"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepends = [
    "automake",
    "pkgconf",
]
makedepends = [
    "libjpeg-turbo-devel",
    "libpng-devel",
    "libseccomp-devel",
    "libxcb-devel",
    "libxpm-devel",
    "linux-headers",
    "pixman-devel",
    "xcb-util-devel",
    "xcb-util-image-devel",
]
pkgdesc = "Wallpaper setting utility for X"
license = "ISC"
url = "https://github.com/stoeckmann/xwallpaper"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "8ef5f6b607a2fb5c840ad9a2f9b21412e2c674a40540298f807be0425f754473"


def post_install(self):
    self.install_license("LICENSE")
