pkgname = "python-mypy_extensions"
pkgver = "1.2.0"
pkgrel = 1
build_style = "python_pep517"
make_check_target = "tests/testextensions.py"
make_check_args = [
    "--deselect",
    "tests/testextensions.py::TypedDictTests::test_py36_class_syntax_usage",
]
hostmakedepends = [
    "python-build",
    "python-flit_core",
    "python-installer",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Extensions for Python typing module"
license = "MIT"
url = "https://github.com/python/mypy_extensions"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "3b1f9f34ae82595acc0488dda4f755cf9738d79ec701f00b3addea0af75b534a"


def post_install(self):
    self.install_license("LICENSE")
