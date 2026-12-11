pkgname = "mollysocket"
pkgver = "1.7.1"
pkgrel = 1
build_style = "cargo"
make_check_args = [
    "--",
    "--skip=config::tests::check_wildcard_endpoint",
    "--skip=utils::post_allowed::tests::test_allowed",
    "--skip=utils::post_allowed::tests::test_post",
    "--skip=ws::tls::tests::connect_untrusted_server",
    "--skip=ws::tls::tests::connect_trusted_server",
]
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = ["dinit-chimera", "openssl4-devel", "rust-std", "sqlite-devel"]
pkgdesc = "Get UnifiedPush notifications on Molly"
license = "AGPL-3.0-or-later"
url = "https://github.com/mollyim/mollysocket"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "b380faf8ca526e92bcbc121d8ac35b88945a6f62b4602dea0df6f7c1f6bfaac7"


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
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "mollysocket"))
    self.install_sysusers(self.files_path / "sysusers.conf")
    self.install_tmpfiles(self.files_path / "tmpfiles.conf")
    self.install_service(self.files_path / "mollysocket")
    self.install_license("LICENSE.txt")
