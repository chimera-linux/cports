pkgname = "tor"
pkgver = "0.4.9.18"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepends = [
    "asciidoc",
    "automake",
    "pkgconf",
]
makedepends = [
    "dinit-chimera",
    "libevent-devel",
    "linux-headers",
    "openssl4-devel",
    "xz-devel",
    "zlib-ng-compat-devel",
    "zstd-devel",
]
checkdepends = ["bash"]
pkgdesc = "Anonymizing overlay network"
license = "BSD-3-Clause"
url = "https://gitlab.com/torproject/tor"
source = f"{url}/-/archive/tor-{pkgver}/tor-tor-{pkgver}.tar.gz"
sha256 = "881e6f1f1c81a84f0bf24f431a13eb259cab85379883e0ca29cc9649e8ce177c"


def post_extract(self):
    # expects openssl engines
    self.rm("src/test/conf_examples/crypto_accel", recursive=True)


def post_install(self):
    # only contains a sample
    self.uninstall("etc")
    self.install_file("src/config/torrc.sample.in", "usr/share/examples/tor")
    self.install_sysusers(self.files_path / "sysusers.conf")
    self.install_tmpfiles(self.files_path / "tmpfiles.conf")
    self.install_service(self.files_path / "tor")
    self.install_license("LICENSE")
