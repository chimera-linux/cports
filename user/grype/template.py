pkgname = "grype"
pkgver = "0.124.0"
pkgrel = 0
build_style = "go"
make_build_args = [
    f"-ldflags= -X main.version={pkgver}",
    "./cmd/grype",
]
hostmakedepends = ["go"]
pkgdesc = "Vulnerability scanner for container images and filesystems"
license = "Apache-2.0"
url = "https://github.com/anchore/grype"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "11e45594f73761fd4442fc9c147fa28845a06bd08c87c647cb33b3036062cbd4"
# Test suite depends on docker
# generates manpages/completions with host bins
options = ["!check", "!cross"]


def post_build(self):
    for shell in ["bash", "fish", "zsh"]:
        with open(self.cwd / f"grype.{shell}", "w") as outf:
            self.do("build/grype", "completion", shell, stdout=outf)


def post_install(self):
    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"grype.{shell}", shell)
