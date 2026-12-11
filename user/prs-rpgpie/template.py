# Keep prs-gnupg-bin, prs-gpgme and prs-rpgpie in sync
pkgname = "prs-rpgpie"
pkgver = "0.5.7"
pkgrel = 1
build_wrksrc = "cli"
build_style = "cargo"
prepare_after_patch = True
_feat = [
    "alias",
    "backend-rpgpie",
    "clipboard",
    "notify",
    "select-fzf-bin",
    "select-skim",
    "tomb",
    "totp",
]
make_build_args = ["--no-default-features", f"--features={','.join(_feat)}"]
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = [
    "dbus-devel",
    "openssl4-devel",
    "pcsc-lite-devel",
    "rust-std",
    "sqlite-devel",
]
pkgdesc = "Password manager CLI inspired by pass"
subdesc = "rpgpie backend"
license = "GPL-3.0-only"
url = "https://timvisee.com/projects/prs"
source = (
    f"https://gitlab.com/timvisee/prs/-/archive/v{pkgver}/prs-v{pkgver}.tar.gz"
)
sha256 = "0ad41003ab48a5309e3f2df0d6fe723babfe66007c980d3d0abf72c0a4d47f59"
# Host binary for completion generation
options = ["!cross"]

if self.profile.arch == "loongarch64":
    broken = "nix crate issues"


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


def post_build(self):
    from cbuild.util import cargo

    for shell in ["bash", "fish", "zsh", "nushell"]:
        with open(self.cwd / f"prs.{shell}", "w") as f:
            self.do(
                cargo.target_path(self, "prs", "../target"),
                "internal",
                "completions",
                shell,
                stdout=f,
            )


def post_install(self):
    for shell in ["bash", "fish", "zsh", "nushell"]:
        self.install_completion(f"prs.{shell}", shell, name="prs")
