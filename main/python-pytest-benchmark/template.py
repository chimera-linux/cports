pkgname = "python-pytest-benchmark"
pkgver = "5.3.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python-pytest"]
checkdepends = [*depends]
pkgdesc = "Pytest fixture for benchmarking"
license = "BSD-2-Clause"
url = "https://github.com/ionelmc/pytest-benchmark"
source = f"$(PYPI_SITE)/p/pytest-benchmark/pytest_benchmark-{pkgver}.tar.gz"
sha256 = "c1ee70a58f9bfb1ac955cc634247a340b0df7bcb949071cfca396f16c6fc3516"
# FIXME
options = ["!check"]

if self.profile.arch in [
    "aarch64",
    "ppc64le",
    "ppc64",
    "ppc",
    "x86_64",
]:
    depends += ["python-py-cpuinfo"]
    checkdepends += ["python-py-cpuinfo"]


def post_install(self):
    self.install_license("LICENSE")
