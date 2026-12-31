pkgname = "contour-terminal"
pkgver = "0.8.0.9335"
pkgrel = 0
_libunicode_ver = "0.9.4"
_boxed_ver = "1.4.3"
_reflection_ver = "0.4.0"
_gsl_ver = "4.1.0"
_ucd_ver = "17.0.0"
build_style = "cmake"
configure_args = [
    "-DCONTOUR_TESTING=ON",
    "-DCONTOUR_WITH_UTEMPTER=OFF",
    "-DCONTOUR_WITH_SYSTEMD=OFF",
    "-DCONTOUR_USE_CPM=OFF",
]
# Skip tests that can't easily run inside of cbuild's headless sandbox
make_check_args = [
    "-E",
    "^(core-cpp-vendored-copy|contour_gui_test|contour_e2e_.*)$",
    # core-cpp would fail to match because we patch it for openssl4 compat;
    # gui & end-to-end tests would fail without display server in bwrap.
]
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "ncurses",
    "ninja",
    "pkgconf",
]
makedepends = [
    "fmt-devel",
    "fontconfig-devel",
    "freetype-devel",
    "harfbuzz-devel",
    "qt6-qtbase-devel",
    "qt6-qtbase-private-devel",
    "qt6-qtmultimedia-devel",
    "qt6-qtwayland-devel",
    "tl-expected",
    "yaml-cpp-devel",
]
checkdepends = ["catch2-devel"]
depends = [
    "qt6-qt5compat",
    "qt6-qtwayland",
]
pkgdesc = (
    "GPU-accelerated VT525-level terminal emulator with session persistence"
)
license = "Apache-2.0"
url = "https://contour-terminal.org"
source = [
    f"https://github.com/contour-terminal/contour/archive/refs/tags/v{pkgver}.tar.gz",
    f"https://github.com/contour-terminal/libunicode/archive/refs/tags/v{_libunicode_ver}.tar.gz",
    f"https://github.com/contour-terminal/boxed-cpp/archive/refs/tags/v{_boxed_ver}.tar.gz",
    f"https://github.com/contour-terminal/reflection-cpp/archive/refs/tags/v{_reflection_ver}.tar.gz",
    f"https://github.com/microsoft/GSL/archive/refs/tags/v{_gsl_ver}.tar.gz",
    f"https://www.unicode.org/Public/{_ucd_ver}/ucd/UCD.zip",
]
source_paths = [
    ".",
    "_deps/sources/libunicode",
    "_deps/sources/boxed-cpp",
    "_deps/sources/reflection-cpp",
    "_deps/sources/GSL",
    f"_deps/sources/libunicode/_ucd/ucd-{_ucd_ver}",
]
sha256 = [
    "068ba98c3c803fc9639c26b1f91c6faa9fc96e1c7b5637bbf338c240fc36be46",
    "aa6bc519712c541649553096c2b722c39a3ede765b9dc2d103012f1f90bec331",
    "75afd9c1627846ed350253b0885a71207a0c2d52f350ded86daa5d18712bad93",
    "898e0d653860f996b0b4881d3715a4d236a25e3e82548426c6079ed5192fea08",
    "0a227fc9c8e0bf25115f401b9a46c2a68cd28f299d24ab195284eb3f1d7794bd",
    "2066d1909b2ea93916ce092da1c0ee4808ea3ef8407c94b4f14f5b7eb263d28e",
]


def post_extract(self):
    (self.cwd / "_deps/sources/CMakeLists.txt").write_text(
        "add_subdirectory(GSL EXCLUDE_FROM_ALL)\n"
        "add_subdirectory(boxed-cpp EXCLUDE_FROM_ALL)\n"
        "add_subdirectory(reflection-cpp EXCLUDE_FROM_ALL)\n"
        "add_subdirectory(libunicode EXCLUDE_FROM_ALL)\n"
    )


def init_configure(self):
    self.configure_args += [
        f"-DLIBUNICODE_UCD_DIR={self.chroot_cwd}/_deps/sources/libunicode/_ucd/ucd-{_ucd_ver}",
    ]


@split("terminfo")
def _(self):
    self.subdesc = "extra terminfo data"

    return ["usr/share/terminfo"]
