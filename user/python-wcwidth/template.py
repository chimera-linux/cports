pkgname = "python-wcwidth"
pkgver = "0.9.6"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
makedepends = ["python-devel"]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Measure display width of unicode strings in a terminal"
license = "MIT"
url = "https://github.com/jquast/wcwidth"
source = f"$(PYPI_SITE)/w/wcwidth/wcwidth-{pkgver}.tar.gz"
sha256 = "17ed780897b9dcc95eb71324425b2bc0500a6f4d4f2461db6ac4fd212daa3f3c"


def post_install(self):
    self.install_license("LICENSE")
