pkgname = "python-josepy"
pkgver = "2.4.0"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    # cryptography dsa deprecation
    "--deselect=tests/jwk_test.py::JWKTest::test_load",
    "--deselect=tests/jwk_test.py::JWKTest::test_load_subclass_wrong_type",
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-poetry-core",
]
depends = ["python-cryptography"]
checkdepends = ["python-pytest", *depends]
pkgdesc = "JOSE protocol implementation in Python"
license = "Apache-2.0"
url = "https://josepy.readthedocs.io/en/latest"
source = f"$(PYPI_SITE)/j/josepy/josepy-{pkgver}.tar.gz"
sha256 = "8fdd9b9303102adfdf08335f2ef0eab830de6adaa3a9a8ef2e06461bf56ae93b"
