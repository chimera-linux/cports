pkgname = "python-css-parser"
pkgver = "1.1.2"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
checkdepends = ["python-pytest"]
pkgdesc = "CSS Cascading Style Sheets library for Python"
license = "LGPL-3.0-or-later"
url = "https://github.com/ebook-utils/css-parser"
source = f"$(PYPI_SITE)/c/css-parser/css_parser-{pkgver}.tar.gz"
sha256 = "51410c9969c111287a2009f9486a1208725194b27d77ba9c3224a0f1ca20d2f5"
