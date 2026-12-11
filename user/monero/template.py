pkgname = "monero"
pkgver = "0.18.5.5"
pkgrel = 0
build_style = "cmake"
configure_args = ["-DSTACK_TRACE=OFF", "-DARCH=default"]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "boost-devel",
    "dinit-chimera",
    "ldns-devel",
    "libexpat-devel",
    "libsodium-devel",
    "libzmq-devel",
    "miniupnpc-devel",
    "openssl4-devel",
    "readline-devel",
    "unbound-devel",
]
pkgdesc = "Digital currency"
license = "BSD-3-Clause"
url = "https://getmonero.org"
source = [
    f"https://github.com/monero-project/monero/archive/v{pkgver}.tar.gz",
    # these are the revisions for the tag, must be updated
    "https://github.com/tevador/RandomX/archive/12f2c2ffe2108d6cf54c391fee33c8bc3646cdab.tar.gz",
    "https://github.com/Tencent/rapidjson/archive/129d19ba7f496df5e33658527a7158c79b99c21c.tar.gz",
    "https://github.com/monero-project/supercop/archive/7934c2ee48ec167e2bd8b2b049f8e1c99d757b7e.tar.gz",
    "https://github.com/trezor/trezor-common/archive/bff7fdfe436c727982cc553bdfb29a9021b423b0.tar.gz",
]
source_paths = [
    ".",
    "external/randomx",
    "external/rapidjson",
    "external/supercop",
    "external/trezor-common",
]
sha256 = [
    "fdc80b9a039644cee79b0dba16ac61bef9b349a6d5f57184118896927d67fc44",
    "887513a538044c50ad0fb8a486c584704ddd7d533d9093731dd4dc3109ab16cd",
    "44b007d419ac21b6affec58991e865ee572346ead19b73cf1c3e4e11c7a81273",
    "9d56a9f097ef56e3bc676ed89f50790f4972b9c9663c111481b5c662b6aeb006",
    "951f4df9dfb2466698e0b0a1b52ec27e4d6f13538ff22f1d6c0ae87f9d07c1b6",
]
# needs some manual setup
options = ["etcfiles", "!cross"]


def post_install(self):
    self.install_license("LICENSE")
    self.install_file("utils/conf/monerod.conf", "etc")
    self.install_service(self.files_path / "monerod")
    self.install_sysusers(self.files_path / "sysusers.conf")
    self.install_tmpfiles(self.files_path / "tmpfiles.conf")


@split("devel")
def _(self):
    self.depends += [self.parent]

    return self.default_devel()
