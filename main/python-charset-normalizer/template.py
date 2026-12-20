pkgname = "python-charset-normalizer"
pkgver = "3.5.3"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
]
checkdepends = ["python-pytest"]
depends = ["python"]
pkgdesc = "Encoding and language detection"
license = "MIT"
url = "https://charset-normalizer.readthedocs.io"
source = f"https://github.com/Ousret/charset_normalizer/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "fdb5df031382113bc88fbadc22a9f9b12542f2a6f8fd91a2954bcea765473f43"
# dependency of pytest
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
