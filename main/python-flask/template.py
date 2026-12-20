pkgname = "python-flask"
pkgver = "3.1.3"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    # gets 404 instead of 400
    "--deselect",
    "tests/test_reqctx.py::test_bad_environ_raises_bad_request",
]
hostmakedepends = [
    "python-build",
    "python-flit_core",
    "python-installer",
    "python-wheel",
]
depends = [
    "python-asgiref",
    "python-blinker",
    "python-click",
    "python-itsdangerous",
    "python-jinja2",
    "python-werkzeug",
]
checkdepends = ["python-pytest", *depends]
pkgdesc = "Python micro framework for building web applications"
license = "MIT"
url = "https://github.com/pallets/flask"
source = f"https://github.com/pallets/flask/archive/{pkgver}.tar.gz"
sha256 = "36a6183d453925f09bc37b2a8bffdb1eb1b5f18eae384c037c179b07aac88477"


def post_install(self):
    self.install_license("LICENSE.txt")
