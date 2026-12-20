pkgname = "python-urwid"
pkgver = "5.4.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-setuptools_scm",
]
depends = ["python-wcwidth"]
checkdepends = [
    "python-gobject",
    "python-pyserial",
    "python-pytest",
    "python-trio",
    "python-twisted",
    *depends,
]
pkgdesc = "Console UI library"
license = "LGPL-2.1-or-later"
url = "https://urwid.org"
source = f"$(PYPI_SITE)/u/urwid/urwid-{pkgver}.tar.gz"
sha256 = "b42e347ce852b80ebb6b23b00187febd45857045557362e788f44853f8a99e47"
