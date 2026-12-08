pkgname = "woff2"
pkgver = "1.0.3"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DCMAKE_POLICY_VERSION_MINIMUM=3.5",
    "-DCANONICAL_PREFIXES=ON",
]
hostmakedepends = ["cmake", "ninja", "pkgconf"]
makedepends = ["brotli-devel"]
renames = ["woff2-libs", "libwoff2common", "libwoff2dec", "libwoff2enc"]
pkgdesc = "Web Open Font Format 2 reference implementation"
license = "MIT"
url = "https://github.com/google/woff2"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "d57762026a77a83f85f6fac7b73fbf431e3258305cdfd8497447bad5b36f36c3"
# no test target
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")


@split("devel")
def _(self):
    return self.default_devel()
