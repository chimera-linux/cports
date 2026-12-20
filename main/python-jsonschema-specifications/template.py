pkgname = "python-jsonschema-specifications"
pkgver = "2025.9.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatch_vcs",
    "python-hatchling",
    "python-installer",
]
checkdepends = [
    "python-pytest",
    "python-referencing",
]
depends = ["python-referencing"]
pkgdesc = "Json Schema meta-schemas and vocabularies, exposed as a Registry"
license = "MIT"
url = "https://github.com/python-jsonschema/jsonschema-specifications"
source = f"$(PYPI_SITE)/j/jsonschema_specifications/jsonschema_specifications-{pkgver}.tar.gz"
sha256 = "b540987f239e745613c7a9176f3edb72b832a4ac465cf02712288397832b5e8d"


def post_install(self):
    self.install_license("COPYING")
