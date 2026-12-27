pkgname = "python-omemo-dr"
pkgver = "1.2.0"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
makedepends = ["python-devel"]
depends = ["python-cryptography", "python-protobuf"]
checkdepends = ["python-pytest", *depends]
pkgdesc = "OMEMO crypto library"
license = "GPL-3.0-or-later"
url = "https://dev.gajim.org/gajim/omemo-dr"
source = f"$(PYPI_SITE)/o/omemo_dr/omemo_dr-{pkgver}.tar.gz"
sha256 = "18b6542b3bb7ed6dce34dd02f32b16401982ba24f0146ddae091dcb92c79a484"
