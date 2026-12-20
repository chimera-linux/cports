pkgname = "python-treq"
pkgver = "26.7.0"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    # needs python-httpbin
    "--ignore=src/treq/test/local_httpbin",
    # needs net
    "--deselect=src/treq/test/test_treq_integration.py",
]
hostmakedepends = [
    "python-build",
    "python-hatchling",
    "python-installer",
]
depends = [
    "python-attrs",
    "python-hyperlink",
    "python-incremental",
    "python-multipart",
    "python-requests",
    "python-twisted",
]
checkdepends = ["python-pytest", *depends]
pkgdesc = "Python requests-like API build on top of Twisted"
license = "MIT"
url = "https://github.com/twisted/treq"
source = f"$(PYPI_SITE)/t/treq/treq-{pkgver}.tar.gz"
sha256 = "43e728e12aca2d897c626cf07dc7b4392749b73de050a7d66e086cb3a6e15da9"


def post_install(self):
    self.install_license("LICENSE")
