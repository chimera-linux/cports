pkgname = "coturn"
pkgver = "4.19.2"
pkgrel = 0
build_style = "gnu_configure"
configure_args = ["--turndbdir=/var/lib/coturn"]
configure_gen = []
make_dir = "."
make_check_target = "test"
hostmakedepends = ["pkgconf"]
makedepends = [
    "dinit-chimera",
    "hiredis-devel",
    "libevent-devel",
    "linux-headers",
    "openssl3-devel",
    "postgresql16-client-devel",
    "sqlite-devel",
]
pkgdesc = "VoIP media traffic NAT traversal server and gateway"
license = "BSD-3-Clause"
url = "https://github.com/coturn/coturn"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "2c80e4dffd0eb410951ba469f5cf8bd9b4a0658afc72d816f5c519c0c988d75c"
options = ["etcfiles"]


def post_install(self):
    self.install_license("LICENSE")
    self.install_service(self.files_path / "coturn")
    self.install_sysusers(self.files_path / "sysusers.conf")
    self.install_tmpfiles(self.files_path / "tmpfiles.conf")
    # copied via tmpfiles instead
    self.rename(
        "var/lib/coturn/turndb", "usr/share/turnserver/turndb", relative=False
    )


@split("devel")
def _(self):
    return self.default_devel()
