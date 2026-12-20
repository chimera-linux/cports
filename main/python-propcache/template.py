pkgname = "python-propcache"
pkgver = "0.5.4"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    # our expandvars removal
    "--ignore=tests/test_pep517_backend.py",
]
hostmakedepends = [
    "python-build",
    "python-cython",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
makedepends = ["python-devel"]
checkdepends = [
    "python-pytest-xdist",
]
depends = ["python"]
pkgdesc = "Property caching"
license = "Apache-2.0"
url = "https://github.com/aio-libs/propcache"
source = f"$(PYPI_SITE)/p/propcache/propcache-{pkgver}.tar.gz"
sha256 = "ff6b113f50bc066a698db5d944d2c6dc7507168dd3341e255a8892fd0715a558"
