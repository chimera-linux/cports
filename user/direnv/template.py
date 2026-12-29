pkgname = "direnv"
pkgver = "2.38.2"
pkgrel = 0
build_style = "go"
hostmakedepends = ["go"]
checkdepends = ["bash"]
pkgdesc = "Environment variables loader"
license = "MIT"
url = "https://github.com/direnv/direnv"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "02c5e873e9ebcf2798513f7dd3775e5b8aace99bfa1e0c1b93091b6d4cbcaffb"


def post_install(self):
    self.install_license("LICENSE")
    self.install_man("man/*.1", glob=True)
