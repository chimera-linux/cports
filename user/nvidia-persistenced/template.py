pkgname = "nvidia-persistenced"
pkgver = "620.85.02"
pkgrel = 0
archs = ["aarch64", "x86_64"]
build_style = "makefile"
make_install_args = ["DO_STRIP="]
make_use_env = True
hostmakedepends = ["pkgconf"]
makedepends = ["libtirpc-devel"]
pkgdesc = "NVIDIA driver persistence daemon"
license = "MIT"
url = "https://www.nvidia.com/en-us/drivers/unix"
source = f"https://github.com/NVIDIA/nvidia-persistenced/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "fee9a20f8a6a5ff970ec52e881d5fbe7e6b98432d26147428f14a7c28900a69a"
# no test suite
options = ["!check"]


def post_install(self):
    self.install_license("COPYING")
