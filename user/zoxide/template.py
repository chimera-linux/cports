pkgname = "zoxide"
pkgver = "0.11.0"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable"]
makedepends = ["rust-std"]
pkgdesc = "Fuzzy cd command for interactive shells"
license = "MIT"
url = "https://github.com/ajeetdsouza/zoxide"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "86f29b85c02341f05d41407357bb061934ad0e9cb4c620cb14be39bf45a36508"


def post_install(self):
    self.install_license("LICENSE")
    self.install_man("man/man1/*.1", glob=True)
    with self.pushd("contrib/completions"):
        self.install_completion("zoxide.bash", "bash")
        self.install_completion("zoxide.fish", "fish")
        self.install_completion("_zoxide", "zsh")
        self.install_completion("zoxide.nu", "nushell")
