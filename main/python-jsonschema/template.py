pkgname = "python-jsonschema"
pkgver = "4.26.0"
pkgrel = 1
build_style = "python_pep517"
# needs pip, jsonpath_ng
make_check_args = [
    "-k",
    "not test_license",
    "--ignore",
    "jsonschema/tests/test_exceptions.py",
]
hostmakedepends = [
    "python-build",
    "python-hatch_vcs",
    "python-hatchling",
    "python-installer",
]
depends = [
    "python-attrs",
    "python-jsonschema-specifications",
    "python-referencing",
    "python-rpds-py",
]
checkdepends = [
    "python-pytest-xdist",
    *depends,
]
pkgdesc = "Implementation of the JSON Schema specification for Python"
license = "MIT"
url = "https://github.com/python-jsonschema/jsonschema"
source = f"$(PYPI_SITE)/j/jsonschema/jsonschema-{pkgver}.tar.gz"
sha256 = "0c26707e2efad8aa1bfc5b7ce170f3fccc2e4918ff85989ba9ffa9facb2be326"


def init_check(self):
    self.make_check_args += [
        f"--numprocesses={self.make_jobs}",
        "--dist=worksteal",
    ]


def post_install(self):
    self.install_license("COPYING")
