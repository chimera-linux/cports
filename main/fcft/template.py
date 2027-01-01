pkgname = "fcft"
pkgver = "3.4.1"
pkgrel = 0
build_style = "meson"
configure_args = ["-Dsvg-backend=resvg"]
hostmakedepends = ["meson", "pkgconf", "scdoc"]
makedepends = [
    "fontconfig-devel",
    "freetype-devel",
    "harfbuzz-devel",
    "pixman-devel",
    "resvg-devel",
    "tllist",
    "utf8proc-devel",
]
pkgdesc = "Simple library for font loading and glyph rasterization"
license = "MIT"
url = "https://codeberg.org/dnkl/fcft"
source = f"{url}/archive/{pkgver}.tar.gz"
sha256 = "fa3cb16c3e089f6fb2aa014d559a6af8e120651a5f25f48db3a73cbb1dd61bf8"


def post_install(self):
    self.rename(
        "usr/share/doc/fcft/LICENSE",
        f"usr/share/licenses/{pkgname}/LICENSE",
        relative=False,
    )


@split("devel")
def _(self):
    return self.default_devel()
