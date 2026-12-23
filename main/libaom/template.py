pkgname = "libaom"
pkgver = "3.15.3"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DBUILD_SHARED_LIBS=ON",
    "-DENABLE_APPS=ON",
    "-DENABLE_EXAMPLES=OFF",
    "-DENABLE_NASM=ON",
    "-DENABLE_TESTS=OFF",
]
hostmakedepends = [
    "cmake",
    "doxygen",
    "nasm",
    "ninja",
    "perl",
    "pkgconf",
    "python",
]
makedepends = ["linux-headers"]
pkgdesc = "Reference implementation of the AV1 codec"
license = "BSD-2-Clause"
url = "https://aomedia.org"
source = f"https://storage.googleapis.com/aom-releases/libaom-{pkgver}.tar.gz"
sha256 = "12c01dc731ed7b5a999e28120b45bf58a002ba3435a4ba2cfbc1e084a27c9c04"
tool_flags = {
    "CFLAGS": ["-D_GNU_SOURCE", "-DNDEBUG"],
    "CXXFLAGS": ["-D_GNU_SOURCE", "-DNDEBUG"],
    "LDFLAGS": ["-Wl,-z,stack-size=2097152"],
}
# requires a testdata download, tests take long
options = ["!check"]

match self.profile.arch:
    case "ppc64":
        configure_args += ["-DENABLE_VSX=0"]
    case "aarch64" | "armv7":
        # requires an explicit assembler
        configure_args += ["-DCMAKE_ASM_COMPILER=clang"]


def post_install(self):
    self.install_license("LICENSE")


@split("devel-static")
def _(self):
    return self.default_static(
        extra=["usr/lib/cmake/AOM/AOMStaticTargets.cmake"]
    )


@split("devel")
def _(self):
    return self.default_devel()


@split("progs")
def _(self):
    return self.default_progs()
