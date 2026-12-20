pkgname = "python-ezgb"
pkgver = "0.2.2"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = [
    "python-pygit2",
]
checkdepends = [
    "python-pytest",
    "python-typing_extensions",
    *depends,
]
pkgdesc = "Library for git-bug issues"
license = "GPL-2.0-or-later"
url = "https://git.kernel.org/pub/scm/utils/ezgb/ezgb.git"
# pypi source does not have conftest.py
source = f"https://git.kernel.org/pub/scm/utils/ezgb/ezgb.git/snapshot/ezgb-{pkgver}.tar.gz"
sha256 = "a4e6a75200c486317f56b9f8ce0a508786f23f051a31853971ad97393dd2d754"
