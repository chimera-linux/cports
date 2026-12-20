pkgname = "python-pikepdf"
pkgver = "10.18.5"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    # aborts
    "--deselect",
    "tests/test_jbig2.py::test_check_specialized_decoder_fallback",
]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
    "python-build",
    "python-installer",
    "python-nanobind",
    "python-scikit_build_core",
    "python-setuptools",
]
makedepends = [
    "python-devel",
    "python-nanobind-devel",
    "qpdf-devel",
]
depends = [
    "python-fonttools",
    "python-jsonschema",
    "python-pillow",
    "python-referencing",
]
checkdepends = [
    "python-hypothesis",
    "python-lxml",
    "python-pytest",
    "python-pytest-xdist",
    *depends,
]
pkgdesc = "Python library for reading and writing PDF files"
license = "MPL-2.0"
url = "https://github.com/pikepdf/pikepdf"
source = (
    f"https://github.com/pikepdf/pikepdf/archive/refs/tags/v{pkgver}.tar.gz"
)
sha256 = "7e3ef5d990daa7fff04ae45aeb9fcedf79cd8f12d3e6c3af1bfca5f9f7b46892"
