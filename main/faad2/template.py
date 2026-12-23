pkgname = "faad2"
pkgver = "2.11.4"
pkgrel = 0
build_style = "cmake"
configure_args = ["-DBUILD_SHARED_LIBS=ON"]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
pkgdesc = "Free AAC decoder"
license = "GPL-2.0-or-later"
url = "https://sourceforge.net/projects/faac"
source = f"https://github.com/knik0/faad2/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "ee479ccbae4a8387ab696e6f21a481bd83fe3881471cafa81b4ae59d7d3aed43"


@split("devel")
def _(self):
    return self.default_devel()
