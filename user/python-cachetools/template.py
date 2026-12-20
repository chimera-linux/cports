pkgname = "python-cachetools"
pkgver = "8.0.5"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-setuptools_scm",
]
checkdepends = ["python-pytest"]
pkgdesc = "Extensible memoizing collections and decorators"
license = "MIT"
url = "https://github.com/tkem/cachetools"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "127ec3101a83a6b21c4efb0c5cc448af6ccb300dbae92d4a19c73c50c16e2aec"


def post_install(self):
    self.install_license("LICENSE")
