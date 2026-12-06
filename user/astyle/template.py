pkgname = "astyle"
pkgver = "3.6.29"
pkgrel = 0
build_style = "cmake"
configure_args = ["-DINSTALL_DOC=ON"]
hostmakedepends = ["cmake", "ninja"]
pkgdesc = "Source code formatter"
license = "MIT"
url = "https://gitlab.com/saalen/astyle"
source = f"{url}/-/archive/{pkgver}/astyle-{pkgver}.tar.gz"
sha256 = "c1e62d849d48dcb23f4691c84f342b088c0dbf9fd2d1c94e49877073318c8062"


def post_install(self):
    self.install_license("AStyle/LICENSE.md")
    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"AStyle/sh-completion/astyle.{shell}", shell)
