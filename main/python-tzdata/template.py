pkgname = "python-tzdata"
pkgver = "2026.6"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = ["python-build", "python-installer", "python-setuptools"]
depends = ["python", "tzdb"]
checkdepends = ["python-pytest"]
pkgdesc = "Python package for IANA time zone data"
license = "Apache-2.0"
url = "https://github.com/python/tzdata"
source = f"$(PYPI_SITE)/t/tzdata/tzdata-{pkgver}.tar.gz"
sha256 = "85d2cd9c09f81f0bb29db27759fc83af4f1e620efb814f8c5bf8b4cc4feece6d"
broken_symlinks = ["usr/lib/python*/site-packages/tzdata/zoneinfo"]


def post_install(self):
    fpath = f"usr/lib/python{self.python_version}/site-packages/tzdata/zoneinfo"
    self.uninstall(fpath)
    self.install_link(fpath, "../../../../share/zoneinfo")
