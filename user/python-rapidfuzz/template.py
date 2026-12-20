pkgname = "python-rapidfuzz"
pkgver = "4.0.1"
pkgrel = 1
build_style = "python_pep517"
make_build_env = {"RAPIDFUZZ_BUILD_EXTENSION": "1"}
hostmakedepends = [
    "ninja",
    "python-build",
    "python-installer",
    "python-scikit_build_core",
]
makedepends = ["python-devel", "rapidfuzz-cpp", "taskflow"]
depends = ["python"]
checkdepends = ["python-hypothesis", "python-pytest"]
pkgdesc = "Rapid fuzzy string matching in Python using various string metrics"
license = "MIT"
url = "https://github.com/rapidfuzz/RapidFuzz"
source = f"$(PYPI_SITE)/r/rapidfuzz/rapidfuzz-{pkgver}.tar.gz"
sha256 = "e8605966c19d216f498e28e8f52ff9f9446dfb2df75666869bf5a8140d50216a"
# python_pep517 doesn't pass a CMake toolchain to scikit-build-core
options = ["!cross"]


def post_install(self):
    self.install_license("LICENSE")
