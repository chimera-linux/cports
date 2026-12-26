pkgname = "chathistorysync"
pkgver = "0.2.1"
pkgrel = 24
build_style = "go"
hostmakedepends = [
    "go",
    "scdoc",
]
pkgdesc = "Synchronization tool for IRC chat history"
license = "AGPL-3.0-only"
url = "https://codeberg.org/emersion/chathistorysync"
source = f"{url}/releases/download/v{pkgver}/chathistorysync-{pkgver}.tar.gz"
sha256 = "e736a1bf55a9957bbc86018b15e938d0f7e28c3499f80cdee73922f34f14e54e"
# no tests
options = ["!check"]


def post_build(self):
    with open(self.cwd / "chathistorysync.1.scd", "rb") as i:
        with open(self.cwd / "chathistorysync.1", "w") as o:
            self.do("scdoc", input=i.read(), stdout=o)


def post_install(self):
    self.install_license("LICENSE")
    self.install_man("chathistorysync.1")
