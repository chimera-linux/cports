pkgname = "python-sphinx_rtd_theme"
pkgver = "3.1.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python", "python-sphinxcontrib-jquery"]
pkgdesc = "Sphinx theme for readthedocs.org"
license = "MIT"
url = "https://github.com/readthedocs/sphinx_rtd_theme"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "7c94acf11375da53e6ebfb3196aad596a6dba22251f299fc770d450106253882"
# No tests available
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
