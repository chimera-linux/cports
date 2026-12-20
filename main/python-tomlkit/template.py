pkgname = "python-tomlkit"
pkgver = "0.15.3"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-poetry-core",
]
checkdepends = ["python-pytest", "python-pyyaml"]
depends = ["python"]
pkgdesc = "Style-preserving TOML python library"
license = "MIT"
url = "https://github.com/python-poetry/tomlkit"
source = f"$(PYPI_SITE)/t/tomlkit/tomlkit-{pkgver}.tar.gz"
sha256 = "b3c3020ec1a4bd469d12e31fb4da938e7f6ba758cdbec3fd9047db63120eaf81"


def post_install(self):
    self.install_license("LICENSE")
