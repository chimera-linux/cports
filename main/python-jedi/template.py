pkgname = "python-jedi"
pkgver = "0.20.2"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python-parso"]
checkdepends = [
    "python-attrs",
    "python-pytest-xdist",
    *depends,
]
pkgdesc = "Autocompletion and analysis library for Python"
license = "MIT"
url = "https://jedi.readthedocs.io/en/latest"
source = f"$(PYPI_SITE)/j/jedi/jedi-{pkgver}.tar.gz"
sha256 = "51e9459f2384f89b4e5cf3da17f542bfaf83ff33291ff06ef675afdcbf2a8301"


def init_check(self):
    self.make_check_args += [
        f"--numprocesses={self.make_jobs}",
        "--dist=worksteal",
    ]


def post_install(self):
    self.install_license("LICENSE.txt")
