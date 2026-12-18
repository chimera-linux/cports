pkgname = "astyle"
pkgver = "3.6.30"
pkgrel = 0
build_style = "cmake"
configure_args = ["-DINSTALL_DOC=ON"]
hostmakedepends = ["cmake", "ninja"]
pkgdesc = "Source code formatter"
license = "MIT"
url = "https://gitlab.com/saalen/astyle"
source = f"{url}/-/archive/{pkgver}/astyle-{pkgver}.tar.gz"
sha256 = "cc124d699ecc7ffe0bce44a3869fb0c5468b45b2a1a7c636cfc1a4d909e60b13"


def post_install(self):
    self.install_license("AStyle/LICENSE.md")
    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"AStyle/sh-completion/astyle.{shell}", shell)
