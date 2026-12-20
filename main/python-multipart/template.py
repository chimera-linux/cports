pkgname = "python-multipart"
pkgver = "2.0.2"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-flit_core",
    "python-installer",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Multipart/form-data parser"
license = "MIT"
url = "https://github.com/defnull/multipart"
source = f"$(PYPI_SITE)/m/multipart/multipart-{pkgver}.tar.gz"
sha256 = "4bf489439b5b97d7e1b4694a0d7b13179657c23c48178be6c5e4cd3c5d12bd4e"


def post_install(self):
    self.install_license("LICENSE")
