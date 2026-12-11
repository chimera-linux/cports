pkgname = "capnproto"
pkgver = "1.6.1"
pkgrel = 0
build_style = "cmake"
configure_args = ["-DBUILD_SHARED_LIBS=ON"]
hostmakedepends = ["cmake", "ninja", "pkgconf"]
makedepends = [
    "libucontext-devel",
    "linux-headers",
    "openssl4-devel",
    "zlib-ng-compat-devel",
]
pkgdesc = "Cap'n Proto serialization/RPC system"
license = "MIT"
url = "https://capnproto.org"
source = f"{url}/capnproto-c++-{pkgver}.tar.gz"
sha256 = "7df1c88ff3923b90355186751f6cbe0a4720965229c86602ab2dc24dd0e7ac50"


if self.profile.cross:
    hostmakedepends += ["capnproto-devel"]
    configure_args += ["-DEXTERNAL_CAPNP=ON", "-DBUILD_TESTING=OFF"]

if self.profile.arch == "armv7":
    # mutex-test.c++ has timing issues
    make_check_args = ["-E", "kj-tests-run"]


def post_install(self):
    self.install_license("LICENSE.txt")


@split("devel")
def _(self):
    return self.default_devel(extra=["usr/bin"])
