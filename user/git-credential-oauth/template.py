pkgname = "git-credential-oauth"
pkgver = "0.18.2"
pkgrel = 0
build_style = "go"
hostmakedepends = ["go"]
pkgdesc = "Oauth credential manager for git"
license = "Apache-2.0"
url = "https://github.com/hickford/git-credential-oauth"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "84361ecd968fe27eb06c7072416eaac4ece51f423712d06586c6c330b4d3160c"


def post_install(self):
    self.install_man("git-credential-oauth.1")
