pkgname = "lego"
pkgver = "5.10.3"
pkgrel = 0
build_style = "go"
make_build_args = ["-ldflags", f"-X main.version={pkgver}"]
hostmakedepends = ["go"]
pkgdesc = "Let's Encrypt/ACME client"
license = "MIT"
url = "https://github.com/go-acme/lego"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "03843879c15b7cf37085da7848889d6d27131a62d71f8fdaa0d026da1236833a"
hardening = []
# check: tests need network access: https://github.com/go-acme/lego/issues/560
options = ["!check"]

if self.profile.arch in ["ppc64le", "ppc64"]:
    # https://github.com/golang/go/issues/82324
    hardening += ["!pie"]


def post_install(self):
    self.install_license("LICENSE")
