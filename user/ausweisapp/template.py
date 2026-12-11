pkgname = "ausweisapp"
pkgver = "2.6.3"
pkgrel = 0
build_style = "cmake"
# Enum in qmltypes is not scoped
make_check_args = ["-E", "(qmllint|qmltypes)"]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
    "qt6-qtbase-devel",
    "qt6-qttools-devel",
]
makedepends = [
    "llhttp-devel",
    "openssl4-devel",
    "pcsc-lite-devel",
    "qt6-qtbase-private-devel",
    "qt6-qtdeclarative-devel",
    "qt6-qtscxml-devel",
    "qt6-qtsvg-devel",
    "qt6-qttools-devel",
    "qt6-qtwebsockets-devel",
]
pkgdesc = "Authentication app for German ID cards"
license = "EUPL-1.2"
url = "https://www.ausweisapp.bund.de"
source = f"https://github.com/Governikus/AusweisApp/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "970d0985ac5ecf6ae96ef78dd4b6a52095d3b6c626ef7897354ad40f4b56c432"


def post_install(self):
    self.install_license("LICENSE.txt")
