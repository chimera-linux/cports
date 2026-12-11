pkgname = "rustypaste"
pkgver = "0.18.2"
pkgrel = 0
build_style = "cargo"
make_build_args = [
    "--no-default-features",
    "--features=openssl",
]
make_install_args = [*make_build_args]
make_check_args = [
    *make_build_args,
    "--",
    "--test-threads=1",
    # both make remote requests to wikimedia
    "--skip=paste::tests::test_paste_data",
    "--skip=server::tests::test_upload_remote_file",
    # openssl4
    "--skip=util::tests::test_validate_remote_url_valid_http",
    "--skip=util::tests::test_validate_remote_url_valid_https",
]
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = [
    "dinit-chimera",
    "openssl4-devel",
    "rust-std",
    "zstd-devel",
]
pkgdesc = "File upload/pastebin service"
license = "MIT"
url = "https://github.com/orhun/rustypaste"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "9468d87e536a7557612470f448d06fb6393e21eaa464eea0c9871cae0dae4879"
options = ["etcfiles"]


def post_install(self):
    self.install_license("LICENSE")
    self.install_sysusers(self.files_path / "sysusers.conf")
    self.install_tmpfiles(self.files_path / "tmpfiles.conf")
    self.install_service(self.files_path / "rustypaste")
    self.install_file("config.toml", "etc/rustypaste")
