pkgname = "python-anyio"
pkgver = "4.16.0"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    # unpackaged dependency
    "--ignore=tests/test_taskgroups.py",
    # needs internet
    "--ignore=tests/test_lazyimport.py",
    # needs more networking than our sandbox can have
    "--ignore=tests/test_sockets.py",
    # fails on ppc64le
    "--deselect=tests/test_pytest_plugin.py::test_dynamic_async_fixture_access_does_not_hang",
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
    "python-wheel",
]
depends = ["python-idna", "python-sniffio"]
checkdepends = [
    "python-blockbuster",
    "python-hypothesis",
    "python-psutil",
    "python-pytest-mock",
    "python-pytest-timeout",
    "python-trio",
    "python-trustme",
    "python-uvloop",
    *depends,
]
pkgdesc = "Asynchronous concurrency and networking framework"
license = "MIT"
url = "https://github.com/agronholm/anyio"
source = f"$(PYPI_SITE)/a/anyio/anyio-{pkgver}.tar.gz"
sha256 = "59bb03251907983d1603d27c3087ddb1e93299ea2163adcdba37899a4fb12ffb"


def post_install(self):
    self.install_license("LICENSE")
