pkgname = "python-acme"
pkgver = "5.12.1"
pkgrel = 1
build_wrksrc = "acme"
build_style = "python_pep517"
make_check_args = [
    # has base64 with + which issues FutureWarning in python 3.15
    "--ignore=src/acme/_internal/tests/challenges_test.py",
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = [
    "python-cryptography",
    "python-josepy",
    "python-openssl",
    "python-pyrfc3339",
    "python-pytz",
    "python-requests",
]
checkdepends = ["python-pytest-xdist", *depends]
pkgdesc = "ACME protocol implementation"
license = "Apache-2.0"
url = "https://github.com/certbot/certbot/tree/master/acme"
source = (
    f"https://github.com/certbot/certbot/archive/refs/tags/v{pkgver}.tar.gz"
)
sha256 = "bbbe4c339e462a5212e8da5a7146a714c0fc76cb2973af2e8f5b6b7383a4d549"


def init_check(self):
    self.make_check_args += [
        f"--numprocesses={self.make_jobs}",
        "--dist=worksteal",
    ]
