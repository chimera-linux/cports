pkgname = "python-httplib2"
pkgver = "0.32.1"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    "--forked",
    # hostname mismatch with openssl 4
    "--ignore",
    "tests/test_https.py",
    # no proxy support
    "--ignore",
    "tests/test_proxy.py",
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["ca-certificates", "python-pyparsing"]
checkdepends = [
    "ca-certificates",
    "python-cryptography",
    "python-pytest",
    "python-pytest-forked",
    "python-pytest-timeout",
    "python-six",
]
pkgdesc = "HTTP client library for Python"
license = "MIT"
url = "https://httplib2.readthedocs.io"
source = f"$(PYPI_SITE)/h/httplib2/httplib2-{pkgver}.tar.gz"
sha256 = "37900eb8a74576bd99fc39ae1dc8409f95f965d45b56cbcb2194bb55f58a90e1"


# Makes tests a lot faster but causes them to fail sometimes :/
# def init_check(self):
#     self.make_check_args += [f"--numprocesses={self.make_jobs}"]


def post_install(self):
    # We patch it to use system cacerts
    self.uninstall(
        f"usr/lib/python{self.python_version}/site-packages/httplib2/cacerts.txt"
    )

    self.install_license("LICENSE")
