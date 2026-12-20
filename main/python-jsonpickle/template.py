pkgname = "python-jsonpickle"
pkgver = "4.1.4"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    # needs atheris
    "--ignore=fuzzing/fuzz-targets/fuzz_unpickle.py",
    # deprecation warnings
    "--ignore=tests/numpy_test.py",
    # needs pandas
    "--ignore=fuzzing/fuzz-targets/utils.py",
    "--ignore=jsonpickle/ext/pandas.py",
    "--ignore=jsonpickle/tags_pd.py",
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
    "python-wheel",
]
depends = ["python"]
checkdepends = [
    "python-numpy",
    "python-pytest",
    # "python-pandas",
    "python-simplejson",
]
pkgdesc = "Serializing any arbitrary object graph into JSON"
license = "BSD-3-Clause"
url = "https://github.com/jsonpickle/jsonpickle"
source = f"$(PYPI_SITE)/j/jsonpickle/jsonpickle-{pkgver}.tar.gz"
sha256 = "8adf24cca611809b55ff5ed2ace850e1a3e4370dad5d363df71569b8f46c9645"


def post_install(self):
    self.install_license("LICENSE")
