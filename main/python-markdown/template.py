pkgname = "python-markdown"
pkgver = "3.11.4"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
checkdepends = ["python-pyyaml"]
depends = ["python"]
pkgdesc = "Python implementation of Markdown"
license = "BSD-3-Clause"
url = "https://github.com/Python-Markdown/markdown"
source = f"$(PYPI_SITE)/M/Markdown/markdown-{pkgver}.tar.gz"
sha256 = "c911a757f33d64a2578bed2d20c57e007b2aedd8a67bceabd593b31143d54ead"


def check(self):
    self.do("python", "-m", "unittest", "discover")


def post_install(self):
    self.install_license("LICENSE.md")
