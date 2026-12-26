pkgname = "tl-expected"
pkgver = "1.3.1"
pkgrel = 0
build_style = "cmake"
configure_args = ["-DEXPECTED_BUILD_TESTS=OFF"]
hostmakedepends = ["cmake", "ninja"]
pkgdesc = "C++11/14/17 std::expected with functional-style extensions"
license = "CC0-1.0"
url = "https://github.com/TartanLlama/expected"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "9a04f4f472fbb5c30bf60402f1ca626c4a76987f867978d0b8a35d7ab3fb8fe7"
# header-only library; tests require legacy catch2 v2
options = ["!autosplit", "!check"]


def post_install(self):
    self.install_license("COPYING")
