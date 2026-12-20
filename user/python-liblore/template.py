pkgname = "python-liblore"
pkgver = "0.10.2"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = [
    "python-authheaders",
    "python-requests",
]
checkdepends = [
    "python-pytest",
    "python-pytest-asyncio",
    "python-responses",
    "python-typing_extensions",
    *depends,
]
pkgdesc = "Library for lore.kernel.org access"
license = "GPL-2.0-or-later"
url = "https://git.kernel.org/pub/scm/utils/liblore/liblore.git"
# pypi source does not have conftest.py
source = f"https://git.kernel.org/pub/scm/utils/liblore/liblore.git/snapshot/liblore-{pkgver}.tar.gz"
sha256 = "66f5858494f6c1844f3af722c3051fd532b21eac5620e60eb7dfc63c67655335"
