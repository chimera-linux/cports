pkgname = "python-uv-dynamic-versioning"
pkgver = "0.14.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatchling",
    "python-installer",
    "python-wheel",
]
depends = [
    "python-dunamai",
    "python-hatchling",
    "python-jinja2",
    "python-tomlkit",
]
pkgdesc = "Version info provider for uv/hatch projects"
license = "MIT"
url = "https://github.com/ninoseki/uv-dynamic-versioning"
source = f"$(PYPI_SITE)/u/uv-dynamic-versioning/uv_dynamic_versioning-{pkgver}.tar.gz"
sha256 = "8642db686ce5c50417035e7a257ac73b7e5c3a7a32c33e45bd7e36ba22eeb648"
# needs a git checkout of uv-dynamic-versioning
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
