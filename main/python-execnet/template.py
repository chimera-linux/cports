pkgname = "python-execnet"
pkgver = "2.1.2"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatch_vcs",
    "python-hatchling",
    "python-installer",
]
depends = ["python"]
checkdepends = [
    "python-pytest",
]
pkgdesc = "Distributed python deployment and communication"
license = "MIT"
url = "https://github.com/pytest-dev/execnet"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "47771d96dc506b62aac01569c4494385ce41f08d2e43928230f27bee7bbb91c5"


def init_build(self):
    self.env["SETUPTOOLS_SCM_PRETEND_VERSION"] = f"{pkgver}"


def post_install(self):
    self.install_license("LICENSE")
