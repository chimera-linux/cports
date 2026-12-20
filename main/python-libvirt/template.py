pkgname = "python-libvirt"
pkgver = "12.10.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "pkgconf",
    "python-build",
    "python-installer",
    "python-setuptools",
]
makedepends = [
    "libvirt-devel",
    "python-devel",
]
depends = ["python"]
checkdepends = [
    "python-lxml",
    "python-pytest",
]
pkgdesc = "Libvirt virtualization API Python3 binding"
license = "LGPL-2.1-or-later"
url = "https://pypi.org/project/libvirt-python"
source = f"https://libvirt.org/sources/python/libvirt_python-{pkgver}.tar.gz"
sha256 = "a9ba640a820cc13ec76c6136375e15db624dbf9980acb45a823f05a7a9fb15f3"
