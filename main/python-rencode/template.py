pkgname = "python-rencode"
pkgver = "1.0.9"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-cython",
    "python-installer",
    "python-poetry-core",
    "python-setuptools",
    "python-wheel",
]
makedepends = ["python-devel"]
depends = ["python"]
pkgdesc = "Python object serialization library"
license = "GPL-3.0-or-later"
url = "https://github.com/aresch/rencode"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "9137cd9771997c9a7711266db269576f32b96b0ff0fe45eea929245f370e2f97"
# FIXME: can't import pythonpath/rencode/_rencode.py when $cwd/rencode already
# exists (precedence)
options = ["!check"]


def build(self):
    self.do("pyproject-build", "--no-isolation", "--wheel", ".")
