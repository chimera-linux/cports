pkgname = "age"
pkgver = "1.4.0"
pkgrel = 0
build_style = "go"
make_build_args = [
    f"-ldflags=-X main.Version={pkgver}",
    "./cmd/...",
    "./extra/...",
]
hostmakedepends = ["go"]
pkgdesc = "File encryption tool"
license = "BSD-3-Clause"
url = "https://github.com/FiloSottile/age"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "9f0d15f26b5cc6c8f5770ba7442c3d42196eb8a10f9ac136c8dae06408a74a72"


def post_install(self):
    self.install_man("doc/*.1", glob=True)
    self.install_license("LICENSE")
