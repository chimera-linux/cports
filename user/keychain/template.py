pkgname = "keychain"
pkgver = "3.0.12"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
checkdepends = ["bash", "openssh", "python-pytest"]
pkgdesc = "Manager for ssh-agent and gpg-agent"
license = "GPL-3.0-or-later"
url = "https://github.com/funtoo/keychain"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "49319f3d8468635577ae63488f1c820b79facec5bb4269c1d8022f05b3764165"


def post_build(self):
    self.do("make", "keychain.1")


def post_install(self):
    self.install_man("keychain.1")
