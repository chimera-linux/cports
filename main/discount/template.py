pkgname = "discount"
pkgver = "3.0.2.0"
pkgrel = 0
# build_style = "cmake"
# cmake_dir = "cmake"
build_style = "configure"
configure_script = "configure.sh"
configure_args = [
    "--container",
    "--cxx-binding",
    "--enable-all-features",
    "--mandir=/usr/share/man",
    "--pkg-config",
    "--prefix=/usr",
    "--shared",
]
make_dir = "."
make_install_target = "install.everything"
make_check_target = "test"
hostmakedepends = ["pkgconf"]
pkgdesc = "Markdown to HTML translator"
license = "BSD-3-Clause"
url = "https://www.pell.portland.or.us/~orc/Code/discount"
source = f"https://github.com/Orc/discount/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "99f6db36d3fff6c99acd21d4c6096176d4ac8785eab319d0faf77ad995b8b7c5"


def post_install(self):
    self.install_license("COPYRIGHT")


@split("devel")
def _(self):
    return self.default_devel()


@split("progs")
def _(self):
    return self.default_progs()
