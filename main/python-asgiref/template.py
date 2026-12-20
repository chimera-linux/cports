pkgname = "python-asgiref"
pkgver = "3.14.0"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    # bogus version check
    "--deselect",
    "tests/test_timeout.py::test_timeout_is_deprecated",
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python"]
checkdepends = ["python-pytest", "python-pytest-asyncio"]
pkgdesc = "ASGI specs, helper code, and adapters"
license = "BSD-3-Clause"
url = "https://github.com/django/asgiref"
source = f"$(PYPI_SITE)/a/asgiref/asgiref-{pkgver}.tar.gz"
sha256 = "3304fce373d20fcfe5aa986f489e93981e8ef83a002c6fa2525d7a549048f928"


def post_install(self):
    self.install_license("LICENSE")
