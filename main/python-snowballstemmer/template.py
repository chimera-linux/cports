pkgname = "python-snowballstemmer"
pkgver = "3.2.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python"]
pkgdesc = "Snowball stemming library collection for Python"
license = "BSD-3-Clause"
url = "https://snowballstem.org"
source = f"$(PYPI_SITE)/s/snowballstemmer/snowballstemmer-{pkgver}.tar.gz"
sha256 = "9fb598dd17dafe7b3679605b40aa54452dc5fad2fb67c860fffef05f67867fe7"
# no tests
options = ["!check"]


def post_install(self):
    self.install_license("COPYING")
