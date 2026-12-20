pkgname = "python-tempora"
pkgver = "5.13.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-flit_core",
    "python-installer",
    "python-wheel",
]
depends = [
    "python-dateutil",
    "python-jaraco.collections",
    "python-jaraco.functools",
    "python-pytz",
]
checkdepends = [
    "python-freezegun",
    "python-pytest",
    *depends,
]
pkgdesc = "Objects and routines pertaining to date and time"
license = "Apache-2.0"
url = "https://github.com/jaraco/tempora"
source = f"$(PYPI_SITE)/t/tempora/tempora-{pkgver}.tar.gz"
sha256 = "1e6fe03d8c9ccec557e58f18bf3743e6c1a7b09b32bcda07b73be233ef5b24c1"
