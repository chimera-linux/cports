pkgname = "libfido2"
pkgver = "1.17.0"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DBUILD_EXAMPLES=OFF",
    "-DBUILD_STATIC_LIBS=OFF",
    "-DUDEV_RULES_DIR=",  # handled by systemd-udev
]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "libcbor-devel",
    "linux-headers",
    "openssl4-devel",
    "udev-devel",
    "zlib-ng-compat-devel",
]
pkgdesc = "Library and tools for FIDO devices over USB or NFC"
license = "BSD-2-Clause"
url = "https://developers.yubico.com/libfido2"
source = (
    f"https://developers.yubico.com/libfido2/Releases/libfido2-{pkgver}.tar.gz"
)
sha256 = "c1012c8871d71b65872fd5ff1a9d6b0838a55683a03e85ba97479ce57129c736"


def post_install(self):
    self.install_license("LICENSE")


@split("devel")
def _(self):
    return self.default_devel()


@split("progs")
def _(self):
    return self.default_progs()
