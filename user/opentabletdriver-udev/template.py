pkgname = "opentabletdriver-udev"
pkgver = "0.6.8.1"
pkgrel = 0
hostmakedepends = ["bash", "jq"]
pkgdesc = "Udev rules for OpenTabletDriver"
license = "LGPL-3.0-or-later"
url = "https://opentabletdriver.net"
source = f"https://github.com/OpenTabletDriver/OpenTabletDriver/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "a5e05d3a07e40edf9cf085a0e5c32e4c356a2e588c3d47105ca6585876f47584"


def build(self):
    with open(f"{self.cwd}/99-opentabletdriver.rules", "w") as o:
        self.do("./generate-rules.sh", stdout=o)


def install(self):
    self.install_file("99-opentabletdriver.rules", "usr/lib/udev/rules.d")
    self.install_file(
        "eng/bash/Generic/usr/lib/modprobe.d/99-opentabletdriver.conf",
        "usr/lib/modprobe.d",
    )
    self.install_file(
        "eng/bash/Generic/usr/lib/modules-load.d/opentabletdriver.conf",
        "usr/lib/modules-load.d",
    )
    self.install_file(
        "eng/bash/Generic/usr/share/libinput/30-vendor-opentabletdriver.quirks",
        "usr/share/libinput",
    )
