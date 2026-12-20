pkgname = "pre-commit"
pkgver = "4.7.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = [
    "bash",
    "git",
    "nodeenv",
    "python-cfgv",
    "python-identify",
    "python-pyyaml",
    "python-virtualenv",
]
checkdepends = [
    "python-pytest",
    "python-pytest-env",
    "python-re-assert",
    *depends,
]
pkgdesc = "Git pre-commit hook framework"
license = "MIT"
url = "https://pre-commit.com"
source = f"https://github.com/pre-commit/pre-commit/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "83a91233c160157d07a18463c4f70159e25075ff2f5a0dbeea88e5498765f07c"


def post_extract(self):
    # most of these fail due to the language stuff not being present
    # and/or needing network and whatnot, they also take an eternity
    self.rm("tests/languages", recursive=True)
    # weird handling of git
    self.rm("tests/main_test.py")
    # calls network
    self.rm("tests/repository_test.py")


def post_install(self):
    self.install_license("LICENSE")
