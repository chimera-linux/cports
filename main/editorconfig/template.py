pkgname = "editorconfig"
pkgver = "0.12.11"
_test_commit = "895b3a65d0d823dbd0acf2bc402376381995d1b1"
pkgrel = 0
build_style = "cmake"
hostmakedepends = ["cmake", "ninja", "pkgconf"]
makedepends = ["pcre2-devel"]
pkgdesc = "EditorConfig core C library"
license = "BSD-2-Clause"
url = "https://editorconfig.org"
source = [
    f"https://github.com/editorconfig/editorconfig-core-c/archive/v{pkgver}.tar.gz",
    f"https://github.com/editorconfig/editorconfig-core-test/archive/{_test_commit}.tar.gz",
]
source_paths = [".", "tests"]
sha256 = [
    "9d8b420b56a969ea3cf784861c72d26fa0e158fa1494d732df2c8a1480d36a5c",
    "997f7fe64b0d8b41d1875151c3b27d299cbdb6879458dc736fd15e1f7eabe02c",
]


def post_install(self):
    self.install_license("LICENSE")


@split("devel")
def _(self):
    return self.default_devel()
