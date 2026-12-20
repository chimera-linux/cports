pkgname = "python-jmespath"
pkgver = "1.1.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python"]
checkdepends = [
    "python-hypothesis",
    "python-pytest-xdist",
]
pkgdesc = "JSON matching expressions"
license = "MIT"
url = "https://jmespath.org"
source = (
    f"https://github.com/jmespath/jmespath.py/archive/refs/tags/{pkgver}.tar.gz"
)
sha256 = "0d602400096d7e6cf89cd52359246696b38ced8fcf992bfbdce9f04981f46864"


def init_check(self):
    self.make_check_args += [f"--numprocesses={self.make_jobs}"]


def post_install(self):
    self.install_license("LICENSE")
