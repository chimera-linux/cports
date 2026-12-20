pkgname = "python-aiohappyeyeballs"
pkgver = "2.7.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-poetry-core",
]
checkdepends = ["python-pytest-asyncio"]
depends = ["python"]
pkgdesc = "Happy eyeballs for pre-resolved hosts"
license = "PSF-2.0"
url = "https://aiohappyeyeballs.readthedocs.io"
source = f"$(PYPI_SITE)/a/aiohappyeyeballs/aiohappyeyeballs-{pkgver}.tar.gz"
sha256 = "065665c041c42a5938ed220bdcd7230f22527fbec085e1853d2402c8a3615d9d"


def post_install(self):
    self.install_license("LICENSE")
