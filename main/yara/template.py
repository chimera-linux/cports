pkgname = "yara"
pkgver = "4.6.0"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--enable-cuckoo",
    "--enable-dex",
    "--enable-magic",
]
hostmakedepends = [
    "automake",
    "flex",
    "libtool",
    "pkgconf",
]
makedepends = [
    "file-devel",
    "jansson-devel",
    "linux-headers",
    "openssl4-devel",
]
pkgdesc = "C library for pattern matching"
license = "BSD-3-Clause"
url = "https://virustotal.github.io/yara"
source = (
    f"https://github.com/VirusTotal/yara/archive/refs/tags/v{pkgver}.tar.gz"
)
sha256 = "61ab80084e3f83e1b73a95057058e2ae1db5f87f291e32654e191d410297f0e5"
# tests may be disabled
options = []

if self.profile.arch in ["loongarch64", "riscv64"]:
    # forkbombs the build machine
    options = ["!check"]


def post_install(self):
    self.install_license("COPYING")


@split("devel")
def _(self):
    return self.default_devel()
