pkgname = "python-pytest-env"
pkgver = "1.11.2"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatch_vcs",
    "python-hatchling",
    "python-installer",
]
depends = ["python-dotenv", "python-pytest-mock"]
checkdepends = [*depends]
pkgdesc = "Pytest plugin for adding environment variables"
license = "MIT"
url = "https://github.com/pytest-dev/pytest-env"
source = f"$(PYPI_SITE)/p/pytest-env/pytest_env-{pkgver}.tar.gz"
sha256 = "c5f77ab5512351059ab8d49e163e13207ca31bb36355a07ae590cc813fdbe0ba"


def post_install(self):
    self.install_license("LICENSE")
