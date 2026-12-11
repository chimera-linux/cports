pkgname = "wgcf"
pkgver = "2.3.1"
pkgrel = 0
build_style = "go"
hostmakedepends = ["go"]
pkgdesc = "Unofficial CLI for Cloudflare Warp"
license = "MIT"
url = "https://github.com/ViRb3/wgcf"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "993b39e3085c9b53556af0e8297859c36ef1a5aeebf51378dabde49479ec1b7d"
hardening = []
# cross: generates completions with host binary
options = ["!cross"]

if self.profile.arch in ["ppc64le", "ppc64"]:
    # https://github.com/golang/go/issues/82324
    hardening += ["!pie"]


def post_build(self):
    for shell in ["bash", "fish", "zsh"]:
        with open(self.cwd / f"wgcf.{shell}", "w") as f:
            self.do(f"{self.make_dir}/wgcf", "completion", shell, stdout=f)


def post_install(self):
    self.install_license("LICENSE")

    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"wgcf.{shell}", shell)
