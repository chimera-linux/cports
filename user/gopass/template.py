pkgname = "gopass"
pkgver = "1.17.8"
pkgrel = 0
build_style = "go"
hostmakedepends = ["go"]
checkdepends = ["git", "gnupg"]
pkgdesc = "Pass-compatible password manager with more features"
license = "MIT"
url = "https://www.gopass.pw"
source = (
    f"https://github.com/gopasspw/gopass/archive/refs/tags/v{pkgver}.tar.gz"
)
sha256 = "0f207f6f58b1cb9991d0f702d6c32fc75b75138f19a7b052bf5d21cfddcfc16d"
# needs initialising git config
options = ["!check"]


def post_install(self):
    self.install_man("gopass.1")
    self.install_license("LICENSE")
    self.install_completion("bash.completion", "bash")
    self.install_completion("zsh.completion", "zsh")
    self.install_completion("fish.completion", "fish")
    self.install_file(
        "contrib/secret-service/org.freedesktop.secrets.service",
        "usr/share/dbus-1/services",
    )
