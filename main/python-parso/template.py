pkgname = "python-parso"
pkgver = "0.8.8"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python"]
checkdepends = ["python-pytest-xdist"]
pkgdesc = "Python module for parsing the Python language"
license = "MIT AND PSF-2.0"
url = "https://parso.readthedocs.io/en/latest"
source = f"$(PYPI_SITE)/p/parso/parso-{pkgver}.tar.gz"
sha256 = "8cc31cc3fce25a75343bfa1bbb4037700fb9f695a6c4c3032b3cc4a53d1b996c"


def init_check(self):
    self.make_check_args += [
        f"--numprocesses={self.make_jobs}",
        "--dist=worksteal",
        "-k",
        # https://github.com/davidhalter/parso/issues/222
        "not test_python_exception_matches",
    ]


def post_install(self):
    self.install_license("LICENSE.txt")
