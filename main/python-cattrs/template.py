pkgname = "python-cattrs"
pkgver = "26.2.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatch_vcs",
    "python-hatchling",
    "python-installer",
]
depends = ["python-attrs", "python-typing_extensions"]
checkdepends = [
    "python-hypothesis",
    "python-pytest-benchmark",
    "python-pytest-xdist",
    *depends,
]
pkgdesc = "Python module for data structuring and unstructuring"
license = "MIT"
url = "https://catt.rs/en/stable"
source = f"$(PYPI_SITE)/c/cattrs/cattrs-{pkgver}.tar.gz"
sha256 = "679132bfdc225c5ee40c024fc42519954767c387f950dc6751946c586bccdc6d"


def init_check(self):
    self.make_check_args += [
        f"--numprocesses={self.make_jobs}",
        "--benchmark-skip",
        "--dist=worksteal",
        "--ignore=tests/strategies/test_include_subclasses.py",
        # python-immutables
        "--ignore=tests/test_cols.py",
        "--ignore=tests/test_unstructure_collections.py",
        # python-msgspec
        "--ignore=bench/test_enums.py",
        "--ignore=tests/preconf/test_msgspec_cpython.py",
        # python-bson
        "--ignore=tests/test_preconf.py",
        "--ignore=tests/preconf/test_pyyaml.py",
        # can't import msgspec it comes with
        "--ignore=tests/preconf/test_msgspec_314_cpython.py",
        # python 3.13
        "--ignore=tests/test_generics.py",
    ]


def post_install(self):
    self.install_license("LICENSE")
