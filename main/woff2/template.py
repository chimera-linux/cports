pkgname = "woff2"
pkgver = "1.0.2"
pkgrel = 2
build_style = "cmake"
configure_args = [
    "-DCMAKE_POLICY_VERSION_MINIMUM=3.5",
    "-DCANONICAL_PREFIXES=ON",
]
hostmakedepends = ["cmake", "ninja", "pkgconf"]
makedepends = ["brotli-devel"]
pkgdesc = "Web Open Font Format 2 reference implementation"
license = "MIT"
url = "https://github.com/google/woff2"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "add272bb09e6384a4833ffca4896350fdb16e0ca22df68c0384773c67a175594"
# no test target
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")


@split("libs")
def _(self):
    self.renames = ["libwoff2common", "libwoff2dec", "libwoff2enc"]
    return self.default_libs()


@split("devel")
def _(self):
    return self.default_devel()
