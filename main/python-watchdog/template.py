pkgname = "python-watchdog"
pkgver = "7.1.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python-pyyaml"]
checkdepends = ["python-pytest"]
pkgdesc = "Python API to monitor file system events"
license = "Apache-2.0"
url = "https://github.com/gorakhargosh/watchdog"
source = f"$(PYPI_SITE)/w/watchdog/watchdog-{pkgver}.tar.gz"
sha256 = "d7dc3bf0c3417c002ee976e958479c54d8ca18cbb3532fadbe69511fa389da15"
# tests don't run
options = ["!check"]
