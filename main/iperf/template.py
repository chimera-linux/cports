pkgname = "iperf"
pkgver = "3.22.1"
pkgrel = 0
build_style = "gnu_configure"
make_dir = "."
hostmakedepends = [
    "automake",
    "slibtool",
]
makedepends = ["openssl4-devel"]
pkgdesc = "IP bandwidth measurement tool"
license = "BSD-3-Clause-LBNL"
url = "https://github.com/esnet/iperf"
# source = f"{url}/releases/download/{pkgver}/iperf-{pkgver}.tar.gz"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "3551bec8ccd166f90404809dd962a62549fada39d98425921887ee13f0ed201c"


def post_install(self):
    self.install_license("LICENSE")


@split("devel")
def _(self):
    return self.default_devel()
