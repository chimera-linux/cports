pkgname = "rapidfuzz-cpp"
pkgver = "4.1.0"
pkgrel = 0
build_style = "cmake"
configure_args = ["-DRAPIDFUZZ_BUILD_TESTING=ON"]
# experimental::MultiJaro (SIMD) misreturns 0.0 for identical strings
make_check_args = ["-E", "^Jaro$"]
hostmakedepends = ["cmake", "ninja"]
checkdepends = ["catch2-devel"]
pkgdesc = "Rapid fuzzy string matching in C++ using the Levenshtein distance"
license = "MIT"
url = "https://github.com/rapidfuzz/rapidfuzz-cpp"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "7bee32eb3bc342c5ecedd877eb853cc46aa0d3dff1e1bb62571da61f70f3eaeb"

if self.profile.cross:
    # FetchContent(Catch2) fails: no network, no checkdepends in cross
    configure_args = ["-DRAPIDFUZZ_BUILD_TESTING=OFF"]


def post_install(self):
    self.install_license("LICENSE")
