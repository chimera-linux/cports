pkgname = "lidm"
pkgver = "2.0.2"
pkgrel = 0
build_style = "makefile"
make_env = {
    "INFO_GIT_REV": "15b8089e370b837792921dffd8f6e57d33bd5381",
}
makedepends = [
    "dinit-chimera",
    "linux-headers",
    "linux-pam-devel",
]
depends = ["nyagetty"]
pkgdesc = (
    "Fully colorful customizable TUI display manager made in C for simplicity"
)
license = "GPL-3.0-or-later"
url = "https://github.com/javalsai/lidm"
source = f"https://github.com/javalsai/lidm/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "08bb013df15987b5a685c5925a41b2c9a8531e4af3c9a097c0dbb1fa8a6d8a79"
# no tests
options = ["!check", "etcfiles"]


def post_install(self):
    self.install_file("themes/*.ini", "usr/share/examples/lidm", glob=True)
    self.install_service("assets/services/dinit", name="lidm")
