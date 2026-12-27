pkgname = "peg"
pkgver = "0.1.19"
pkgrel = 0
build_style = "makefile"
hostmakedepends = ["gmake"]
pkgdesc = "Recursive-descent parser generators for C"
license = "MIT"
url = "https://www.piumarta.com/software/peg"
source = f"https://www.piumarta.com/software/peg/peg-{pkgver}.tar.gz"
sha256 = "0013dd83a6739778445a64bced3d74b9f50c07553f86ea43333ae5fab5c2bbb4"
# Upstream failed to update snapshot test for 0.1.19
options = ["!check"]


def install(self):
    self.make.install(
        [
            f"ROOT={self.chroot_destdir}",
            "PREFIX=/usr",
            f"MANDIR={self.chroot_destdir}/usr/share/man/man1",
        ]
    )


def post_install(self):
    self.install_license("LICENSE.txt")
