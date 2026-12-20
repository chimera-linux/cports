pkgname = "python-shtab"
pkgver = "1.14.2"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
    "python-wheel",
]
depends = ["python"]
checkdepends = ["bash", "python-click", "python-pytest"]
pkgdesc = "Shell completion generation for Python CLI applications"
license = "Apache-2.0"
url = "https://docs.iterative.ai/shtab"
source = f"$(PYPI_SITE)/s/shtab/shtab-{pkgver}.tar.gz"
sha256 = "6e08308e8506a01c94aae409315c3267db9a070c479c911f0f8b3c4eb4ffaa4d"
