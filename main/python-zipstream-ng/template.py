pkgname = "python-zipstream-ng"
pkgver = "1.9.3"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatchling",
    "python-installer",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Streamable zip file generator"
license = "LGPL-3.0-only"
url = "https://github.com/pR0Ps/zipstream-ng"
source = f"$(PYPI_SITE)/z/zipstream-ng/zipstream_ng-{pkgver}.tar.gz"
sha256 = "6cebd055025699c0af594c76a9452cdf13f4be67ee005b6907f0d3c9c6f44ced"
