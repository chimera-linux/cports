pkgname = "chipass"
pkgver = "2026.11.2"
pkgrel = 0
build_style = "cmake"
configure_args = ["-DCHIPASS_WITH_UPDATE_CHECK=OFF"]
# TODO: https://codeberg.org/ChiPass/ChiPass/issues/193
# icondownloader reaches the internet
make_check_args = ["-j1", "-E", "icondownloader"]
make_check_env = {"LC_ALL": "en_US.UTF-8"}
make_check_wrapper = ["wlheadless-run", "-c", "kwin", "--"]
hostmakedepends = [
    "appstream",
    "asciidoctor",
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "argon2-devel",
    "botan-devel",
    "libedit-readline-devel",
    "libusb-devel",
    "libx11-devel",
    "libxtst-devel",
    "minizip-devel",
    "pcsc-lite-devel",
    "qrencode-devel",
    "qt6-qt5compat-devel",
    "qt6-qtbase-devel",
    "qt6-qtsvg-devel",
    "qt6-qttools-devel",
    "qt6-qttranslations",
    "zlib-ng-compat-devel",
    "zxcvbn-c-devel",
]
depends = [
    "cmd:wl-copy!wl-clipboard",
    "cmd:xclip!xclip",
]
checkdepends = ["kwin", "xwayland-run"]
pkgdesc = "Password manager"
license = "GPL-2.0-only OR GPL-3.0-only"
url = "https://codeberg.org/ChiPass/ChiPass"
source = f"https://codeberg.org/ChiPass/ChiPass/releases/download/v{pkgver}/ChiPass-{pkgver}-source.tar.bz2"
sha256 = "92ab6f01d21bdbfe3f462b01fd686873983f54bd627ce0a7b567f12a3eec1de0"
# check may be disabled
options = []

if self.profile.arch in ["loongarch64"]:
    # gui test crashes, FIXME
    options += ["!check"]
