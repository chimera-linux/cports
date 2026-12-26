pkgname = "lf"
pkgver = "42"
pkgrel = 0
build_style = "go"
make_build_args = [f"-ldflags=-X main.gVersion={pkgver}"]
hostmakedepends = ["go"]
pkgdesc = "Terminal file manager"
license = "MIT"
url = "https://github.com/gokcehan/lf"
source = f"{url}/archive/refs/tags/r{pkgver}.tar.gz"
sha256 = "7a8f7c2c86419270b713b6235dced7b9d0e68732e74a1e0f375f774fff4023ca"


def post_install(self):
    self.install_license("LICENSE")
    self.install_file("lf.desktop", "usr/share/applications")
    self.install_man("lf.1")
    with self.pushd("etc"):
        self.install_completion("lf.zsh", "zsh")
        self.install_completion("lf.bash", "bash")
        self.install_completion("lf.fish", "fish")
        self.install_completion("lf.nu", "nushell")
