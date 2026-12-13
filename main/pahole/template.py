pkgname = "pahole"
pkgver = "1.32"
pkgrel = 1
_commit = "9722a4b6ca771c28b191ae290b1f73289cbbe1f2"
build_style = "cmake"
configure_args = [
    "-D__LIB=lib",
    "-DLIBBPF_EMBEDDED=OFF",
]
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "argp-standalone",
    "elfutils-devel",
    "libbpf-devel",
    "linux-headers",
    "musl-obstack-devel",
    "zlib-ng-compat-devel",
]
pkgdesc = "Debug information utilities"
license = "GPL-2.0-only"
url = "https://git.kernel.org/pub/scm/devel/pahole/pahole.git"
# source = f"https://fedorapeople.org/~acme/dwarves/dwarves-{pkgver}.tar.xz"
source = f"https://git.kernel.org/pub/scm/devel/pahole/pahole.git/snapshot/pahole-{_commit}.tar.gz"
sha256 = "2c011484fafb20f91aacc06398c43ea517262c979fa542021cb20cee9bc633ab"
tool_flags = {
    # see libbpf comment about bpf headers
    "CFLAGS": ["-I/usr/include/bpf/uapi"],
    "CXXFLAGS": ["-I/usr/include/bpf/uapi"],
}


@split("devel")
def _(self):
    return self.default_devel()
