pkgname = "blake3"
pkgver = "1.8.9"
pkgrel = 0
build_style = "cmake"
configure_args = ["-DBUILD_SHARED_LIBS=ON", "-DBLAKE3_USE_TBB=ON"]
cmake_dir = "c"
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = ["onetbb-devel"]
pkgdesc = "BLAKE3 cryptographic hash implementation"
license = "CC0-1.0 OR Apache-2.0"
url = "https://github.com/BLAKE3-team/BLAKE3"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "e5c4e4cc0cf38530aa34ed9db3579e0bcfb8a130029f724196a7e8ec9be69748"
hardening = ["vis", "cfi"]


def post_install(self):
    self.install_license("LICENSE_CC0")


@split("devel")
def _(self):
    return self.default_devel()
