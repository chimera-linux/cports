pkgname = "zathura-pdf-poppler"
pkgver = "2026.12.22"
pkgrel = 0
build_style = "meson"
hostmakedepends = ["meson", "pkgconf"]
makedepends = [
    "poppler-devel",
    "zathura-devel",
]
checkdepends = ["check-devel"]
depends = ["zathura"]
pkgdesc = "PDF support for zathura"
subdesc = "poppler backend"
license = "Zlib"
url = "https://pwmt.org/projects/zathura-pdf-poppler"
source = f"{url}/download/zathura-pdf-poppler-{pkgver}.tar.xz"
sha256 = "1bf4063c32818980851ff1fc09c97e81049fe6db9a8dec7cfff6be0be910cf9f"


def post_install(self):
    self.install_license("LICENSE")
