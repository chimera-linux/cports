pkgname = "zig"
pkgver = "0.18.0.1813"
pkgrel = 0
build_style = "cmake"
configure_args = [
    # dodge -Dstrip
    "-DCMAKE_BUILD_TYPE=RelWithDebInfo",
    "-DZIG_EXTRA_BUILD_ARGS=-Dno-langref;-Dno-build-docs",
    "-DZIG_PIE=ON",
    "-DZIG_SHARED_LLVM=ON",
    "-DZIG_TARGET_MCPU=baseline",
]
hostmakedepends = [
    "cmake",
    "ninja",
]
makedepends = [
    "libxml2-devel",
    "linux-headers",
    "llvm23-clang-devel",
    "llvm23-devel",
    "llvm23-lld-devel",
    "ncurses-devel",
    "zlib-ng-compat-devel",
    "zstd-devel",
]
pkgdesc = "Zig programming language toolchain"
license = "MIT"
url = "https://ziglang.org"
source = "https://ziglang.org/builds/zig-0.18.0-dev.1813+f034c7617.tar.xz"
# source = f"https://ziglang.org/download/{pkgver}/zig-{pkgver}.tar.xz"
sha256 = "e60fc90ca5658ea5ae4b569c4532de9b18115827d1b3c8de34d6b01a36aa681c"
# lighten up the build, only applies to bootstrap and just slows down the build
tool_flags = {"CFLAGS": ["-U_FORTIFY_SOURCE"]}
env = {"ZIG_GLOBAL_CACHE_DIR": "/cbuild_cache/zig"}
hardening = ["!int", "!scp", "!ssp", "!var-init"]
options = ["!lto"]

match self.profile.arch:
    case "x86_64" | "aarch64":
        pass
    case _:
        # disable tests on other archs, a lot of them fail
        options += ["!check"]


def check(self):
    self.do(
        self.make_dir + "/stage3/bin/zig",
        "build",
        "test",
        "-Dskip-non-native",
        "-Dversion-string=0.18.0",
        # f"-Dversion-string={self.pkgver}",
    )


def install(self):
    self.install_license("LICENSE")
    self.install_files(f"{self.make_dir}/stage3/bin", "usr")
    self.install_files(f"{self.make_dir}/stage3/lib", "usr")
