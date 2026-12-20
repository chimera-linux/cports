pkgname = "python-jaraco.text"
pkgver = "4.3.0"
pkgrel = 1
build_style = "python_pep517"
# runnable cli depending on typer
make_check_args = [
    "--ignore",
    "jaraco/text/show-newlines.py",
    "--ignore",
    "jaraco/text/strip-prefix.py",
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
    "python-wheel",
]
depends = [
    "python-jaraco.context",
    "python-jaraco.functools",
    "python-more-itertools",
]
checkdepends = [
    "python-pytest",
    *depends,
]
pkgdesc = "Routines to deal with text"
license = "MIT"
url = "https://github.com/jaraco/jaraco.text"
source = f"$(PYPI_SITE)/j/jaraco_text/jaraco_text-{pkgver}.tar.gz"
sha256 = "ddd5eb6259d0701e08cb642c8d6b63bcc73947d03df9239ea67bbef911b3e4e1"


def post_install(self):
    self.install_license("LICENSE")
