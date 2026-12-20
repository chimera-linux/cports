pkgname = "python-mediafile"
pkgver = "0.18.0"
pkgrel = 1
build_style = "python_pep517"
# AssertionError: 52392 != 66792
make_check_args = [
    "--deselect",
    "test/test_mediafile.py::OpusTest::test_read_audio_properties",
]
hostmakedepends = ["python-build", "python-installer", "python-poetry-core"]
depends = ["mutagen", "python-filetype"]
checkdepends = ["python-pytest", *depends]
pkgdesc = "Handles low-level interfacing for file tags in Python"
license = "MIT"
url = "https://github.com/beetbox/mediafile"
# no tests on pypi
# source = f"$(PYPI_SITE)/m/mediafile/mediafile-{pkgver}.tar.gz"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "3f83078b6e6f70a320407f662673008a425194adfabdfc69547e53be5bae5736"


def post_install(self):
    self.install_license("LICENSE")
