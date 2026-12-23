pkgname = "chromaprint"
pkgver = "1.6.2"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DCMAKE_POLICY_VERSION_MINIMUM=3.5",
    "-DBUILD_TOOLS=ON",
]
hostmakedepends = ["cmake", "ninja", "pkgconf"]
makedepends = ["fftw-devel", "ffmpeg-devel"]
pkgdesc = "Library that extracts fingerprints from any audio source"
license = "MIT AND LGPL-2.1-only"
url = "https://acoustid.org/chromaprint"
source = f"https://github.com/acoustid/chromaprint/releases/download/v{pkgver}/chromaprint-{pkgver}.tar.gz"
sha256 = "d54ada62c16b2db396d3251ec54fc7a58909c163131a1cfcf7fa6407dbc14360"


def post_install(self):
    self.install_license("LICENSE.md")


@split("devel")
def _(self):
    return self.default_devel()
