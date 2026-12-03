pkgname = "prismlauncher"
pkgver = "12.0.0"
pkgrel = 1
build_style = "cmake"
configure_args = [
    "-DLauncher_BUILD_PLATFORM=chimeralinux",
]
configure_env = {"JAVA_HOME": "/usr/lib/jvm/java-17-openjdk"}
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "ninja",
    "openjdk17-jdk",
    "pkgconf",
    "qt6-qtbase",
    "scdoc",
]
makedepends = [
    "cmark-devel",
    "gamemode-devel",
    "glfw-devel",
    "jemalloc-devel",
    "libarchive-devel",
    "openal-soft-devel",
    "qrencode-devel",
    "qt6-qtbase-devel",
    "qt6-qtnetworkauth-devel",
    "qt6-qtsvg-devel",
    "sdl3-devel",
    "tomlplusplus-devel",
    "zlib-ng-compat-devel",
]
pkgdesc = "Minecraft launcher with multiple instances support"
license = "GPL-3.0-or-later"
url = "https://github.com/PrismLauncher/PrismLauncher"
source = f"{url}/releases/download/{pkgver}/prismlauncher-{pkgver}.tar.gz"
sha256 = "b6fee9f716234c5b12a328ed4bf8532263124033e5485bbab1e600beb0d78f05"


@split("natives")
def _(self):
    self.subdesc = "native default libs"
    self.install_if = [self.parent]
    self.dynamic_shlibs = [
        "libglfw.so.3",
        "libjemalloc.so.2",
        "libopenal.so.1",
        "libSDL3.so.0",
    ]
    self.options = ["empty"]

    return []
