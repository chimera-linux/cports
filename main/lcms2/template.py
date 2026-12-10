pkgname = "lcms2"
pkgver = "2.20"
pkgrel = 0
build_style = "meson"
configure_args = [
    "-Djpeg=enabled",
    "-Dtiff=enabled",
    "-Dutils=true",
]
hostmakedepends = ["meson", "pkgconf"]
makedepends = ["libjpeg-turbo-devel", "libtiff-devel"]
pkgdesc = "Small-footprint color management engine"
license = "MIT"
url = "https://littlecms.com"
source = f"https://github.com/mm2/Little-CMS/releases/download/lcms{pkgver}/lcms2-{pkgver}.tar.gz"
sha256 = "18ff5504fa9cc8a2b1f3591180d90ead16c8a2ea78e530523b46eab70e1ca6b9"
hardening = ["vis", "!cfi"]


def post_install(self):
    self.install_license("LICENSE")


@split("devel")
def _(self):
    self.depends += makedepends

    return self.default_devel()


@split("progs")
def _(self):
    return self.default_progs()
