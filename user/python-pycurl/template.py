pkgname = "python-pycurl"
pkgver = "7.49.1"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    # kills the whole test run without an error
    "--ignore",
    "tests/test_subclass_finalize.py",
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
makedepends = ["curl-devel", "openssl4-devel", "python-devel"]
checkdepends = [
    "python-flaky",
    "python-flask",
    "python-pytest",
    "python-websockets",
]
pkgdesc = "Python3 interface to libcurl"
license = "LGPL-2.0-or-later AND MIT"
url = "http://pycurl.io"
source = f"$(PYPI_SITE)/p/pycurl/pycurl-{pkgver}.tar.gz"
sha256 = "585a18be40347ac9129efa41dec37e7250fb3f204d88be91cee77284e327a899"


def post_install(self):
    for f in self.cwd.glob("COPYING-*"):
        self.install_license(f)
