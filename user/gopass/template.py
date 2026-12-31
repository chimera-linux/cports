pkgname = "gopass"
pkgver = "1.18.2"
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
sha256 = "27955f53f1edcb3d95da84fa67fe99f19d52d7dfd1284100c34df4a872b62427"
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
