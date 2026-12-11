pkgname = "tiny"
pkgver = "0.13.0"
pkgrel = 1
build_style = "cargo"
make_build_args = [
    "--no-default-features",
    "--features",
    "tls-native,desktop-notifications",
    "--bin",
    "tiny",
]
make_install_args = [*make_build_args]
make_check_args = [*make_build_args]
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = ["dbus-devel", "openssl4-devel", "rust-std"]
pkgdesc = "Terminal IRC client"
license = "MIT"
url = "https://github.com/osa1/tiny"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "599697fa736d7500b093566a32204691093bd16abd76f43a76b761487a7c584c"

if self.profile.arch in ["loongarch64"]:
    broken = "outdated nix crate, can't update"


def pre_prepare(self):
    # openssl 4
    self.do(
        "cargo",
        "update",
        "--package",
        "openssl-sys",
        "--precise",
        "0.9.118",
        allow_network=True,
    )
    self.do(
        "cargo",
        "update",
        "--package",
        "openssl",
        "--precise",
        "0.10.82",
        allow_network=True,
    )


def install(self):
    self.cargo.install(wrksrc="crates/tiny")
    self.install_license("LICENSE")
