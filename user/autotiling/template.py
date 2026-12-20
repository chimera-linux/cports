pkgname = "autotiling"
pkgver = "1.9.4"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python-i3ipc"]
pkgdesc = "Automatically switch horizontal/vertical split orientation in sway"
license = "GPL-3.0-or-later"
url = "https://github.com/nwg-piotr/autotiling"
# not uploaded to pypi
# source = f"$(PYPI_SITE)/a/autotiling/autotiling-{pkgver}.tar.gz"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "fc3ffea5bf074482236fc39b38943ef123fd27f5c2e7136a628a0608e6917109"
# No test suite
options = ["!check"]
