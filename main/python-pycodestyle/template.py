pkgname = "python-pycodestyle"
pkgver = "2.15.0"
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
pkgdesc = "Python style guide checker"
license = "MIT"
url = "https://github.com/PyCQA/pycodestyle"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "3cb6afba1667f13b4ca7884154299108ef8e633a36526e29412a5cec7b5db4bd"


def post_install(self):
    self.install_license("LICENSE")
