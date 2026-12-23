pkgname = "miniupnpc"
pkgver = "2.3.5"
pkgrel = 0
build_style = "cmake"
configure_args = ["-DUPNPC_BUILD_SAMPLE=OFF"]
hostmakedepends = ["cmake", "ninja", "pkgconf"]
pkgdesc = "UPnP client library"
license = "BSD-3-Clause"
url = "http://miniupnp.free.fr"
source = f"{url}/files/miniupnpc-{pkgver}.tar.gz"
sha256 = "b9a1e57233216c5f62572de6d628e73e910f50cdb71e9c0eb89b169ce154d256"


def post_install(self):
    # whoever actually needs this can resurrect it
    self.uninstall("usr/bin/external-ip.sh")
    self.install_license("LICENSE")


@split("devel")
def _(self):
    return self.default_devel()
