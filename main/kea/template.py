pkgname = "kea"
pkgver = "3.2.1"
pkgrel = 0
build_style = "meson"
configure_args = ["-Drunstatedir=run"]
hostmakedepends = [
    "meson",
    "pkgconf",
]
makedepends = [
    "boost-devel",
    "dinit-chimera",
    "gtest-devel",
    "heimdal-devel",
    "log4cplus",
    "openssl3-devel",
    "postgresql16-client-devel",
    "python-devel",
]
checkdepends = ["procps"]
pkgdesc = "Alternative DHCP implementation by ISC"
license = "MPL-2.0"
url = "https://kea.isc.org"
source = f"https://downloads.isc.org/isc/kea/cur/{pkgver[: pkgver.rfind('.')]}/kea-{pkgver}.tar.xz"
sha256 = "3478220be62b3aa361a2c7f97d5d2989b934f7864e82d4bd17056e1e208b9735"
options = ["etcfiles"]


def post_install(self):
    self.install_tmpfiles(self.files_path / "tmpfiles.conf")
    self.install_service(self.files_path / "kea-ctrl-agent")
    self.install_service(self.files_path / "kea-dhcp-ddns")
    self.install_service(self.files_path / "kea-dhcp4")
    self.install_service(self.files_path / "kea-dhcp6")


@split("devel")
def _(self):
    return self.default_devel()
