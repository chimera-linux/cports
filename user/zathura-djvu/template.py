pkgname = "zathura-djvu"
pkgver = "2026.12.22"
pkgrel = 0
build_style = "meson"
hostmakedepends = [
    "meson",
    "pkgconf",
]
makedepends = [
    "djvulibre-devel",
    "zathura-devel",
]
depends = ["zathura"]
pkgdesc = "Djvu support for zathura"
license = "Zlib"
url = "https://pwmt.org/projects/zathura-djvu"
source = f"{url}/download/zathura-djvu-{pkgver}.tar.xz"
sha256 = "df154f95eaee70249eca41a7f61fdd45576e4c57571c8f5bc1680fc14e6023c5"


def post_install(self):
    self.install_license("LICENSE")
