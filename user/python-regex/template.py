pkgname = "python-regex"
pkgver = "2026.12.19"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
makedepends = ["python-devel"]
checkdepends = ["python-pytest"]
pkgdesc = "Extended regex module for Python"
license = "Apache-2.0"
url = "https://github.com/mrabarnett/mrab-regex"
# not uploaded to pypi
# source = f"$(PYPI_SITE)/r/regex/regex-{pkgver}.tar.gz"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "14ad73d67d42a8394cf5b4b008c0f75c4d3156886d020b151330af920f6f7f42"
# can't import the native lib? works when installed
options = ["!check"]
