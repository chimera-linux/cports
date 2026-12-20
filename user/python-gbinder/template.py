pkgname = "python-gbinder"
pkgver = "1.3.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "pkgconf",
    "python-build",
    "python-cython",
    "python-installer",
    "python-setuptools",
]
makedepends = [
    "libgbinder-devel",
    "python-devel",
]
pkgdesc = "Python bindings for libgbinder"
license = "GPL-3.0-or-later"
url = "https://github.com/erfanoabdi/gbinder-python"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "27837fad61b741968a552d0b884e3d534b3b3cd1c92423018933972bc3aa9353"
# check: needs manually running script in .py with manual setup
options = ["!check"]

if self.profile.wordsize == 32:
    broken = "passes pointer types unsafely (long* to long long* argument)"
