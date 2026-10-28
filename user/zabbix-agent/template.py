pkgname = "zabbix-agent"
pkgver = "8.0.0"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--sysconfdir=/usr/lib/zabbix-agent",
    "--enable-agent",
    "--enable-ipv6",
    "--with-libcurl",
    "--with-libpcre2",
    "--with-openssl",
]
make_dir = "."
hostmakedepends = ["automake", "pkgconf"]
makedepends = [
    "curl-devel",
    "dinit-chimera",
    "libevent-devel",
    "linux-headers",
    "openssl3-devel",
    "pcre2-devel",
    "zlib-ng-compat-devel",
]
pkgdesc = "Zabbix monitoring agent"
license = "AGPL-3.0-only"
url = "https://www.zabbix.com"
source = f"https://cdn.zabbix.com/zabbix/sources/stable/{pkgver[:3]}/zabbix-{pkgver}.tar.gz"
sha256 = "55469ac599fd1443370ecf4288655d4d62109ad3a686711c4f3e0d428338ca77"
tool_flags = {
    "CFLAGS": ["-D_LARGEFILE64_SOURCE"],
    # needed for loadable modules
    "LDFLAGS": ["-Wl,--export-dynamic"],
}
# no test suite
options = ["!check"]


def post_install(self):
    self.install_license("COPYING")
    self.install_sysusers(self.files_path / "sysusers.conf")
    self.install_tmpfiles(self.files_path / "tmpfiles.conf")
    self.install_service(self.files_path / "zabbix-agentd-rundir")
    self.install_service(self.files_path / "zabbix-agentd")
