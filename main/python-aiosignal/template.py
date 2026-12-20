pkgname = "python-aiosignal"
pkgver = "1.4.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python-frozenlist"]
checkdepends = ["python-pytest-asyncio", *depends]
pkgdesc = "List of registered asynchronous callbacks"
license = "Apache-2.0"
url = "https://github.com/aio-libs/aiosignal"
source = f"$(PYPI_SITE)/a/aiosignal/aiosignal-{pkgver}.tar.gz"
sha256 = "f47eecd9468083c2029cc99945502cb7708b082c232f9aca65da147157b251c7"
