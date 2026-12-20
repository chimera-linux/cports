pkgname = "gallery-dl"
pkgver = "1.32.22"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    # needs internet
    "--deselect=test/test_results.py",
    "-k",
    "not test_init",
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = ["python-requests"]
checkdepends = ["python-pytest", *depends]
pkgdesc = "CLI program to download image galleries/collections"
license = "GPL-2.0-or-later"
url = "https://codeberg.org/mikf/gallery-dl"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "887dea2301ae1df3e730bcf54730fdecc754f0892f36516198bd8c0d60312bfd"


def pre_build(self):
    self.do("make", "man", "completion")
