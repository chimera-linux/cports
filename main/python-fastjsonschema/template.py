pkgname = "python-fastjsonschema"
pkgver = "2.22.3"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    # hangs
    "--deselect=tests/test_examples.py",
    "--benchmark-skip",
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python"]
checkdepends = ["python-pytest-benchmark"]
pkgdesc = "Python json schema validator"
license = "BSD-3-Clause"
url = "https://horejsek.github.io/python-fastjsonschema"
source = f"$(PYPI_SITE)/f/fastjsonschema/fastjsonschema-{pkgver}.tar.gz"
sha256 = "8330c91b027dcf941efcb7b1f0998515ff95d177ea15bbabdfe8671965620901"


def post_install(self):
    self.install_license("LICENSE")
