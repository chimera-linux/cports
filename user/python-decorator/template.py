pkgname = "python-decorator"
pkgver = "5.3.2"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Python library for decorators"
license = "BSD-2-Clause"
url = "https://github.com/micheles/decorator"
source = f"$(PYPI_SITE)/d/decorator/decorator-{pkgver}.tar.gz"
sha256 = "d9883f1b8259e3bfc42565d0bc6fdc760012008552aa449f75efd2d48319b82b"


def check(self):
    self.do(
        "python",
        "-m",
        "unittest",
        "discover",
        "-s",
        "tests",
        env={"PYTHONPATH": "src"},
    )


def post_install(self):
    self.install_license("LICENSE.txt")
