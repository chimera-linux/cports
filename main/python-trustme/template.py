pkgname = "python-trustme"
pkgver = "1.2.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatchling",
    "python-installer",
    "python-wheel",
]
depends = ["python-cryptography", "python-idna"]
checkdepends = [
    "python-openssl",
    "python-pytest",
    "python-service-identity",
    *depends,
]
pkgdesc = "Fake CA for testing"
license = "GPL-3.0-or-later"
url = "https://trustme.readthedocs.io"
source = f"$(PYPI_SITE)/t/trustme/trustme-{pkgver}.tar.gz"
sha256 = "6528ba2bbc7f2db41f33825c8dd13e3e3eb9d334ba0f909713c8c3139f4ae47f"
