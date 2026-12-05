pkgname = "fscryptctl"
pkgver = "1.3.0"
pkgrel = 0
build_style = "makefile"
make_build_target = "fscryptctl"
make_install_target = "install-bin"
makedepends = ["linux-headers"]
pkgdesc = "Small C tool for Linux filesystem encryption"
license = "Apache-2.0"
url = "https://github.com/google/fscryptctl"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "d9e2497866da4d0d8eb2dc126a9c18261b6de5aeb73dbccd18d51a6a6fd89b7b"
hardening = ["vis", "cfi"]
# test suite requires mount with fscrypt support
options = ["!check"]


def post_install(self):
    self.install_file("README.md", "usr/share/doc/fscryptctl")
