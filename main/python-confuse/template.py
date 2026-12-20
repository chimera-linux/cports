pkgname = "python-confuse"
pkgver = "2.3.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = ["python-build", "python-poetry-core", "python-installer"]
depends = ["python-pyyaml", "python-typing_extensions"]
checkdepends = ["python-pytest", *depends]
pkgdesc = "YAML config files for Python"
license = "MIT"
url = "https://github.com/beetbox/confuse"
source = f"$(PYPI_SITE)/c/confuse/confuse-{pkgver}.tar.gz"
sha256 = "b51cd33c36319cf8ab4bade81d16df3e7135af01ffa3f51a60e131b9d5156cd3"


def post_install(self):
    self.install_license("LICENSE")
