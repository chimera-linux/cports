pkgname = "python-pyproject_api"
pkgver = "1.14.2"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatch_vcs",
    "python-hatchling",
    "python-installer",
]
checkdepends = ["python-pytest-mock"]
depends = ["python"]
pkgdesc = "API to interact with the python pyproject.toml based projects"
license = "MIT"
url = "https://pypi.org/project/pyproject-api"
source = f"$(PYPI_SITE)/p/pyproject_api/pyproject_api-{pkgver}.tar.gz"
sha256 = "ca518ea59b8640691cda7dbb5ece3f3006c784a468640fc1bfa8cb18c8d9f9b3"


def post_install(self):
    self.install_license("LICENSE")
