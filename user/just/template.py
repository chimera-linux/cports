pkgname = "just"
pkgver = "1.60.0"
pkgrel = 0
build_style = "cargo"
# skip tests that fail when run outside of git repo
make_check_args = ["--", "--skip", "completions::bash"]
make_check_env = {"XDG_RUNTIME_DIR": "/tmp"}
hostmakedepends = ["cargo-auditable"]
makedepends = ["rust-std"]
checkdepends = ["bash", "python"]
pkgdesc = "Save and run commands from justfile"
license = "CC0-1.0"
url = "https://github.com/casey/just"
source = f"{url}/archive/{pkgver}.tar.gz"
sha256 = "cafc7ad44e53829ff49b1c678a7c203490e209b54ba2285a76a76ae28531ef59"
# generates completions and man page with host binary
options = ["!cross"]


def post_build(self):
    from cbuild.util import cargo

    with open(self.cwd / "just.1", "w") as f:
        self.do(
            cargo.target_path(self, "just"),
            "--man",
            stdout=f,
        )


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "just"))
    self.install_man("just.1")
    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"completions/just.{shell}", shell)
    self.install_completion("completions/just.nu", "nushell")
    self.install_license("LICENSE")
