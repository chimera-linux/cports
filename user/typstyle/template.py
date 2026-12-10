pkgname = "typstyle"
pkgver = "0.15.4"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable"]
makedepends = ["rust-std"]
pkgdesc = "Typst code formatter"
license = "Apache-2.0"
url = "https://github.com/Enter-tainer/typstyle"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "80a5e7f1042bdd6fd4c4979c34ade7ce547a6b25dbd97273291358b91f0d9b55"

if self.profile.wordsize == 32:
    broken = "needs atomic64"

if self.profile.arch in ["loongarch64"]:
    broken = "sigbus in tests"


def post_build(self):
    from cbuild.util import cargo

    for shell in ["bash", "fish", "zsh"]:
        with open(f"{self.cwd}/typstyle.{shell}", "w") as o:
            self.do(
                cargo.target_path(self, "typstyle"),
                "completions",
                shell,
                stdout=o,
            )


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "typstyle"))
    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"typstyle.{shell}", shell)
