pkgname = "libexttextcat"
pkgver = "3.4.9"
pkgrel = 0
build_style = "gnu_configure"
configure_args = ["--disable-werror"]
# out of tree builds don't install .lm files
make_dir = "."
hostmakedepends = ["pkgconf", "automake", "libtool"]
checkdepends = ["bash"]
pkgdesc = "N-Gram-Based Text Categorization library"
license = "BSD-3-Clause"
url = "https://wiki.documentfoundation.org/Libexttextcat"
source = f"https://dev-www.libreoffice.org/src/libexttextcat/libexttextcat-{pkgver}.tar.xz"
sha256 = "71e9a3cc6c4a270efd61d76281664341e1fb0412b591f1939516413a992d1e87"


def post_install(self):
    self.install_license("LICENSE")


@split("progs")
def _(self):
    return self.default_progs()


@split("devel")
def _(self):
    return self.default_devel()
