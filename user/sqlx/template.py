pkgname = "sqlx"
pkgver = "0.9.1"
pkgrel = 0
build_style = "cargo"
make_build_args = [
    "-p",
    "sqlx-cli",
    "--no-default-features",
    "--features=native-tls,postgres,sqlite-unbundled,completions",
]
make_check_args = [*make_build_args]
hostmakedepends = [
    "cargo-auditable",
    "pkgconf",
]
makedepends = [
    "openssl4-devel",
    "rust-std",
    "sqlite-devel",
]
pkgdesc = "Rust sql toolkit cli utility"
license = "Apache-2.0 OR MIT"
url = "https://github.com/launchbadge/sqlx"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "fe9fbc189073157e7e0e3b2804cae6567bd4e5067ee95a828514df27e95c328f"
# generates completions with host binary
# checks fail with config file reads
options = ["!cross", "!check"]


def post_build(self):
    from cbuild.util import cargo

    for shell in ["bash", "fish", "zsh"]:
        with open(self.cwd / f"sqlx.{shell}", "w") as outf:
            self.do(
                cargo.target_path(self, "sqlx"),
                "completions",
                shell,
                stdout=outf,
            )


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "sqlx"))
    self.install_bin(cargo.target_path(self, "cargo-sqlx"))
    self.install_license("LICENSE-MIT")
    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"sqlx.{shell}", shell)
