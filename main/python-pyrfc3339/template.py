pkgname = "python-pyrfc3339"
pkgver = "2.1.2"
pkgrel = 1
build_style = "python_pep517"
make_build_env = {"SETUPTOOLS_SCM_PRETEND_VERSION": pkgver}
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Generate and parse RFC 3339 timestamps"
license = "MIT"
url = "https://github.com/kurtraschke/pyRFC3339"
# pypi has no tests
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "4c8ccd0b76daa7a594dfd2cd830f6a35c3eae5e53f1b0e4766298e41046e262b"
# tests require nose
# options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.txt")
