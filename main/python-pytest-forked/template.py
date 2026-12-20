pkgname = "python-pytest-forked"
pkgver = "1.7.5"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-setuptools_scm",
    "python-wheel",
]
depends = [
    "python-py",
    "python-pytest",
]
checkdepends = [*depends]
pkgdesc = "Pytest plugin for testing parallelisation"
license = "MIT"
url = "https://github.com/pytest-dev/pytest-forked"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "7b85ddf4ac3540fe5c721bc2f885f635732a3f3900dfa62f249ec86979af9469"


def post_extract(self):
    # weird fnmatch behavior
    self.rm("testing/test_xfail_behavior.py")


def init_build(self):
    self.env["SETUPTOOLS_SCM_PRETEND_VERSION"] = f"{pkgver}"


def post_install(self):
    self.install_license("LICENSE")
