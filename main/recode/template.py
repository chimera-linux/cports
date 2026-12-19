pkgname = "recode"
pkgver = "3.7.17"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepends = [
    "automake",
    "bison",
    "flex",
    "gettext-devel",
    "libtool",
    "libtool-devel",
    "python",
    "texinfo",
]
checkdepends = [
    "python-cython",
    "python-devel",
    "python-setuptools",
]
pkgdesc = "Charset converter tool and library"
license = "GPL-3.0-or-later AND LGPL-3.0-only"
url = "https://github.com/rrthomas/recode"
source = f"{url}/releases/download/v{pkgver}/recode-{pkgver}.tar.gz"
sha256 = "1b0aebe7283b79ff46bc0a06ee21faf65b4d0b304632cbc855721c25583d8ea3"


@split("devel")
def _(self):
    return self.default_devel()
