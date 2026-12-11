pkgname = "monero-gui"
pkgver = "0.18.5.5"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DSTACK_TRACE=OFF",
    "-DARCH=default",
    "-DVERSION_IS_RELEASE=true",
]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "boost-devel",
    "hidapi-devel",
    "libgcrypt-devel",
    "libsodium-devel",
    "libzmq-devel",
    "miniupnpc-devel",
    "openssl4-devel",
    "qt6-qtbase-devel",
    "qt6-qtdeclarative-devel",
    "qt6-qtsvg-devel",
    "qt6-qttools-devel",
    "readline-devel",
    "unbound-devel",
    "xz-devel",
]
depends = ["qt6-qtsvg"]
pkgdesc = "GUI wallet for Monero digital currency"
license = "BSD-3-Clause"
url = "https://getmonero.org"
source = [
    f"https://github.com/monero-project/monero-gui/archive/v{pkgver}.tar.gz",
    # these are the revisions for the tag, must be updated
    "https://github.com/dlbeer/quirc/archive/f2e4271ae43a15d9263704e07bc86cba5697d74d.tar.gz",
    "https://github.com/monero-project/monero/archive/618450bc6b3c9fc87f82156c9b6153f6af00b814.tar.gz",
    # these are monero externals for the revision above
    "https://github.com/tevador/RandomX/archive/12f2c2ffe2108d6cf54c391fee33c8bc3646cdab.tar.gz",
    "https://github.com/Tencent/rapidjson/archive/129d19ba7f496df5e33658527a7158c79b99c21c.tar.gz",
    "https://github.com/monero-project/supercop/archive/7934c2ee48ec167e2bd8b2b049f8e1c99d757b7e.tar.gz",
    "https://github.com/trezor/trezor-common/archive/bff7fdfe436c727982cc553bdfb29a9021b423b0.tar.gz",
]
source_paths = [
    ".",
    "external/quirc",
    "monero",
    "monero/external/randomx",
    "monero/external/rapidjson",
    "monero/external/supercop",
    "monero/external/trezor-common",
]
sha256 = [
    "cc435b2a91a7e29be2d9529d49e253148aefd9dce765960723a9adfc40d73723",
    "b8c3d3a3a6644395f9187951aba0cba7b1503566924b38c2a26c285b4686eee7",
    "830daf25437e9e97f6f41241a9cda646e1224519ff4c97c031d00419e90f4784",
    "887513a538044c50ad0fb8a486c584704ddd7d533d9093731dd4dc3109ab16cd",
    "44b007d419ac21b6affec58991e865ee572346ead19b73cf1c3e4e11c7a81273",
    "9d56a9f097ef56e3bc676ed89f50790f4972b9c9663c111481b5c662b6aeb006",
    "951f4df9dfb2466698e0b0a1b52ec27e4d6f13538ff22f1d6c0ae87f9d07c1b6",
]
# needs some manual setup
options = ["!cross"]


def install(self):
    # skip installing another copy of monero, we only want the gui wallet
    self.install_bin(f"{self.make_dir}/bin/monero-wallet-gui")
    self.install_license("LICENSE")
