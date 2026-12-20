pkgname = "python-uvloop"
pkgver = "0.24.0"
pkgrel = 1
build_style = "python_pep517"
# needs to be run out of tree else the imports fail
make_check_target = "../tests"
make_check_args = [
    "--ignore=../tests/test_executors.py",
    "--ignore=../tests/test_regr1.py",
]
make_check_wrapper = ["env", "-C", ".cbuild-checkenv"]
hostmakedepends = [
    "python-build",
    "python-cython",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
makedepends = ["libuv-devel", "python-devel"]
depends = ["python"]
checkdepends = [
    "python-openssl",
    "python-psutil",
    "python-pytest",
]
pkgdesc = "Event loop using libuv"
license = "Apache-2.0 OR MIT"
url = "https://github.com/MagicStack/uvloop"
source = f"$(PYPI_SITE)/u/uvloop/uvloop-{pkgver}.tar.gz"
sha256 = "5249873ab53a31c2593c5edcfe0cbb334c733b3f15740e0b8576bb3b66c7ce3b"


def post_install(self):
    self.install_license("LICENSE-MIT")
