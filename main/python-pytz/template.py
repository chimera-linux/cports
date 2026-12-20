pkgname = "python-pytz"
pkgver = "2026.6"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
checkdepends = ["python-pytest"]
depends = ["python", "tzdb"]
pkgdesc = "Python timezone library"
license = "MIT"
url = "https://pythonhosted.org/pytz"
source = f"$(PYPI_SITE)/p/pytz/pytz-{pkgver}.tar.gz"
sha256 = "3b0fc2727707663d6e517936f444fd8a8b240f1fc32f4bf7ee03274245945284"
broken_symlinks = ["usr/lib/python*/site-packages/pytz/zoneinfo"]
# TODO
options = ["!check"]


def post_install(self):
    for f in (self.destdir / "usr/lib").glob(
        "python*/site-packages/pytz/zoneinfo"
    ):
        self.rm(f, recursive=True)
        f.symlink_to("/usr/share/zoneinfo")

    self.install_license("LICENSE.txt")
