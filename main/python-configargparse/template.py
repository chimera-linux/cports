pkgname = "python-configargparse"
pkgver = "1.10.2"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
    "python-wheel",
]
depends = ["python"]
checkdepends = ["python-pytest", "python-pyyaml"]
pkgdesc = "Drop-in replacement for argparse"
license = "MIT"
url = "https://github.com/bw2/ConfigArgParse"
source = f"$(PYPI_SITE)/C/ConfigArgParse/configargparse-{pkgver}.tar.gz"
sha256 = "2deb0b3d6d46ff6e3218fcd350127507c5e3c11e21c8072a9fb24531dfc9bd4a"


def post_install(self):
    self.install_license("LICENSE")
