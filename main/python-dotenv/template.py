pkgname = "python-dotenv"
pkgver = "1.2.4"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
checkdepends = [
    "python-click",
    "python-pytest",
    "python-sh",
]
depends = ["python"]
pkgdesc = "Python module that reads env vars from a .env file"
license = "BSD-3-Clause"
url = "https://saurabh-kumar.com/python-dotenv"
source = f"$(PYPI_SITE)/p/python-dotenv/python_dotenv-{pkgver}.tar.gz"
sha256 = "f0d53e69935a851c0dcc78f3ab7aaccd8cabef0b92382b576b824212902873c0"


def post_install(self):
    self.install_license("LICENSE")
