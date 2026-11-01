pkgname = "nvidia-xconfig"
pkgver = "620.85.02"
pkgrel = 0
archs = ["aarch64", "x86_64"]
build_style = "makefile"
make_install_args = ["DO_STRIP="]
make_use_env = True
hostmakedepends = ["pkgconf"]
makedepends = ["libpciaccess-devel"]
pkgdesc = "NVIDIA xorg.conf configurator"
license = "GPL-2.0-or-later"
url = "https://www.nvidia.com/en-us/drivers/unix"
source = f"https://github.com/NVIDIA/nvidia-xconfig/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "b2ca7beb3d3c2284c1ed8d97f765857aed2f83723b5282f198006b2df342471f"
# no test suite
options = ["!check"]
