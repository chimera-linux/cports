pkgname = "qpdf"
pkgver = "12.4.3"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DBUILD_DOC_PDF=OFF",
    "-DINSTALL_EXAMPLES=OFF",
]
make_check_env = {"LANG": "C"}
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "libjpeg-turbo-devel",
    "openssl4-devel",
    "zlib-ng-compat-devel",
]
checkdepends = ["perl"]
pkgdesc = "Command-line tool and C++ library for PDF files"
license = "Apache-2.0"
url = "https://github.com/qpdf/qpdf"
source = f"{url}/releases/download/v{pkgver}/qpdf-{pkgver}.tar.gz"
sha256 = "c65364f01a47bdbbe3347288fcb47974138192b780827ef815fc677429733563"


@split("devel")
def _(self):
    self.renames = ["libqpdf-devel"]

    return self.default_devel()


@split("libs")
def _(self):
    self.renames = ["libqpdf-libs"]

    return self.default_libs()
