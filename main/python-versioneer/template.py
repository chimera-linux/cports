pkgname = "python-versioneer"
pkgver = "0.30"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Version-string manager for python-setuptools projects"
license = "Unlicense"
url = "https://github.com/python-versioneer/python-versioneer"
source = f"$(PYPI_SITE)/v/versioneer/versioneer-{pkgver}.tar.gz"
sha256 = "697506f246140c80859e5ea4b1433fd80eff649a806e7cfc853f64fb3fc056a8"


def check(self):
    self.do("python", "setup.py", "make_versioneer")
    self.do("python", "-m", "unittest", "discover", "test")


def post_install(self):
    self.install_license("LICENSE")
