pkgname = "ada"
pkgver = "4.1.1"
pkgrel = 0
build_style = "cmake"
configure_args = [
    # these want cpm
    "-DADA_BENCHMARKS=OFF",
    "-DADA_TESTING=OFF",
    "-DADA_TOOLS=OFF",
    "-DBUILD_SHARED_LIBS=ON",
]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
pkgdesc = "URL parser library"
license = "MIT OR Apache-2.0"
url = "https://www.ada-url.com"
source = f"https://github.com/ada-url/ada/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "ed818cfe260ec063e1f1d93fdafca4d158162ba515369bef085adc366a03a41c"


def post_install(self):
    self.install_license("LICENSE-MIT")


@split("devel")
def _(self):
    return self.default_devel()
