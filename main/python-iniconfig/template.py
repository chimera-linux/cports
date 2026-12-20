pkgname = "python-iniconfig"
pkgver = "2.3.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = ["python-build", "python-installer", "python-hatch_vcs"]
checkdepends = ["python-pytest", "python-py"]
depends = ["python"]
pkgdesc = "Brain-dead simple config-ini parsing"
license = "MIT"
url = "https://github.com/RonnyPfannschmidt/iniconfig"
source = f"$(PYPI_SITE)/i/iniconfig/iniconfig-{pkgver}.tar.gz"
sha256 = "67f4b9c50da0dedf52af349e7749a80a9057a5031199791b906c3bb3ae878960"
# dependency of pytest
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
