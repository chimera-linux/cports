pkgname = "python-syrupy"
pkgver = "7.0.4"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatchling",
    "python-installer",
]
depends = ["python-pytest"]
checkdepends = [*depends]
pkgdesc = "Pytest snapshot plugin"
license = "Apache-2.0"
url = "https://syrupy-project.github.io/syrupy"
source = f"$(PYPI_SITE)/s/syrupy/syrupy-{pkgver}.tar.gz"
sha256 = "c800567e58860075a8b1da7743f5eb2f711edb3cf55895207cb897c3948b792a"
# unpackaged dependencies
options = ["!check"]
