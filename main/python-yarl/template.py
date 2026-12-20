pkgname = "python-yarl"
pkgver = "1.25.1"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    # can't find native module
    "--ignore=tests/test_query_to_pairs.py",
    "--ignore=tests/test_quoting.py",
    "--ignore=tests/test_quoting_hypothesis.py",
]
hostmakedepends = [
    "python-build",
    "python-cython",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
makedepends = ["python-devel"]
depends = ["python-idna", "python-multidict", "python-propcache"]
checkdepends = [
    "python-hypothesis",
    "python-pytest-xdist",
    *depends,
]
pkgdesc = "Yet another URL library"
license = "Apache-2.0"
url = "https://yarl.readthedocs.io"
source = f"$(PYPI_SITE)/y/yarl/yarl-{pkgver}.tar.gz"
sha256 = "03dd38de09bc213e9a8b29761eec33ee1d5318dac0e49d8af36e4d27830e23a7"
