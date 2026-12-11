pkgname = "hostapd"
pkgver = "2.12.2"
pkgrel = 0
build_wrksrc = "hostapd"
build_style = "makefile"
make_install_args = ["BINDIR=/usr/bin"]
make_use_env = True
hostmakedepends = ["pkgconf"]
makedepends = [
    "dinit-chimera",
    "libnl-devel",
    "linux-headers",
    "openssl4-devel",
]
pkgdesc = "IEEE 802.11 AP, IEEE 802.1X/WPA/WPA2/EAP/RADIUS Authenticator"
license = "BSD-3-Clause"
url = "https://w1.fi/hostapd"
source = f"https://w1.fi/releases/hostapd-{pkgver}.tar.gz"
sha256 = "f5288647328d761c618929a5b3f012ab534bbaaff597975f4f53332126e31f44"
# No tests available
options = ["!check"]


def init_configure(self):
    self.cp("defconfig", ".config")


def post_install(self):
    self.install_license("README")
    self.install_service(self.files_path / "hostapd")
