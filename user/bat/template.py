pkgname = "bat"
pkgver = "0.27.0"
pkgrel = 0
build_style = "cargo"
prepare_after_patch = True
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = [
    "oniguruma-devel",
    "rust-std",
    "zlib-ng-compat-devel",
]
checkdepends = ["bash", "git"]
pkgdesc = "Cat with syntax highlighting"
license = "MIT OR Apache-2.0"
url = "https://github.com/sharkdp/bat"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "e7da57c30a7bf3c731bbc95d0be29ef14bab9e26ef8f0871df8ccaee241678dc"


def pre_prepare(self):
    # 1.1.4 has ppc64le libc mismatch for statx
    self.do(
        "cargo",
        "update",
        "--package",
        "rustix",
        "--precise",
        "1.1.6",
        allow_network=True,
    )


def init_build(self):
    self.make_build_env["BAT_ASSETS_GEN_DIR"] = f"{self.chroot_cwd}/gen"


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "bat"))
    self.install_man("gen/assets/manual/bat.1")
    self.install_license("LICENSE-MIT")
    self.install_completion("gen/assets/completions/bat.bash", "bash")
    self.install_completion("gen/assets/completions/bat.fish", "fish")
    self.install_completion("gen/assets/completions/bat.zsh", "zsh")
