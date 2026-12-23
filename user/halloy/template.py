pkgname = "halloy"
pkgver = "2026.10.1"
pkgrel = 0
build_style = "cargo"
hostmakedepends = [
    "cargo-auditable",
    "pkgconf",
]
makedepends = [
    "alsa-lib-devel",
    "libxcb-devel",
    "openssl4-devel",
    "rust-std",
    "sqlite-devel",
    "zstd-devel",
]
pkgdesc = "IRC client"
license = "GPL-3.0-or-later"
url = "https://halloy.chat"
source = f"https://github.com/squidowl/halloy/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "6ec34c7a4df290f7a07d43428fb188a795c6d099953d2adc9b8e540c119a8a97"
# no tests in top-level project
options = ["!check"]

if self.profile.wordsize == 32:
    broken = "needs atomic64"


def pre_prepare(self):
    # ppc64le: https://github.com/bytecodealliance/rustix/issues/1675
    self.do(
        "cargo",
        "update",
        "--package",
        "rustix@1.1.4",
        "--precise",
        "1.1.6",
        allow_network=True,
    )


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "halloy"))
    with self.pushd("assets/linux"):
        self.install_file(
            "org.squidowl.halloy.desktop",
            "usr/share/applications",
        )
        self.install_file(
            "org.squidowl.halloy.appdata.xml",
            "usr/share/metainfo",
        )
        self.install_files("icons", "usr/share")
