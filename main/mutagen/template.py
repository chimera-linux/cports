pkgname = "mutagen"
pkgver = "1.48.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python"]
checkdepends = ["python-hypothesis", "python-pytest"]
pkgdesc = "Audio tagger implemented in Python"
license = "GPL-2.0-or-later"
url = "https://github.com/quodlibet/mutagen"
source = f"https://github.com/quodlibet/mutagen/archive/refs/tags/release-{pkgver}.tar.gz"
sha256 = "779f18015af1b28af59bd80c6292aa8151ca7e5fe6a36e17a394dda515981a5e"
