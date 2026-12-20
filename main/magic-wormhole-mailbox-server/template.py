pkgname = "magic-wormhole-mailbox-server"
pkgver = "0.8.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = [
    "python-attrs",
    "python-autobahn",
    "python-twisted",
]
checkdepends = [
    "python-mock",
    "python-pytest",
    "python-treq",
    *depends,
]
pkgdesc = "Rendezvous/mailbox server for Magic Wormhole clients"
license = "MIT"
url = "https://github.com/magic-wormhole/magic-wormhole-mailbox-server"
source = f"$(PYPI_SITE)/m/magic-wormhole-mailbox-server/magic_wormhole_mailbox_server-{pkgver}.tar.gz"
sha256 = "c6426c4658cc66722bec0f4231bd52e8088e43379a8508776208dd0252a58273"


def post_install(self):
    self.install_license("LICENSE")
