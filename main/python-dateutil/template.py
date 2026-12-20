pkgname = "python-dateutil"
pkgver = "4.0.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatch_vcs",
    "python-hatchling",
    "python-installer",
    "python-tzdata",
    "python-wheel",
]
depends = ["python-tzdata"]
checkdepends = ["python-pytest", *depends]
pkgdesc = "Extensions for python datetime"
license = "Apache-2.0"
url = "https://github.com/dateutil/dateutil"
source = f"$(PYPI_SITE)/p/python-dateutil/python_dateutil-{pkgver}.tar.gz"
sha256 = "d7295ff14fdc0f92f662100bfb6c551d160ca090f2939f1ec5b9794265c03f06"
# cycle with python-freezegun
options = ["!check"]
