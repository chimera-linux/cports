pkgname = "nvme-cli"
pkgver = "3.3"
pkgrel = 0
build_style = "meson"
configure_args = [
    "-Ddefault_library=shared",
    "-Dplugin-modules=disabled",
    "-Dtests=false",
]
hostmakedepends = [
    "bash",
    "meson",
    "ninja",
    "pkgconf",
]
makedepends = [
    "json-c-devel",
    "keyutils-devel",
    "kmod-devel",
    "linux-headers",
    "openssl3-devel",
    "util-linux-uuid-devel",
    "zlib-ng-compat-devel",
]
pkgdesc = "NVMe management command line interface"
license = "GPL-2.0-or-later"
url = "https://github.com/linux-nvme/nvme-cli"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "41cb53ccc6aa2c7678fefef5a047f7920f0c31dee34e3cc96ea4389d236d6fe5"
hardening = ["vis", "cfi"]
# require /dev nvme device
options = ["etcfiles", "!check"]


def post_install(self):
    self.uninstall("usr/lib/systemd/system")


@split("libs")
def _(self):
    return self.default_libs()


@split("devel")
def _(self):
    return self.default_devel()
