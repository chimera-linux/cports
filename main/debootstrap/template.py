pkgname = "debootstrap"
pkgver = "1.0.145"
pkgrel = 0
build_style = "makefile"
depends = [
    "cmd:ar!llvm-binutils",
    "cmd:gpgv!gnupg",
    "cmd:mount!util-linux-mount",
    "cmd:umount!util-linux-mount",
    "cmd:wget!wget2",
    "cmd:xzcat!xz",
    "cmd:zstdcat!zstd-progs",
    "debian-archive-keyring",
]
pkgdesc = "Debian bootstrapping tool"
license = "MIT"
url = "https://salsa.debian.org/installer-team/debootstrap"
source = f"{url}/-/archive/{pkgver}/debootstrap-{pkgver}.tar.gz"
sha256 = "28c3b1cf94eb834195c1d54e4218dc9271bf56a991279e8548420b6f3d8ee8a9"
# check: no tests
options = ["!check"]


def post_install(self):
    self.rename("usr/sbin", "bin")
    self.install_license("debian/copyright")
