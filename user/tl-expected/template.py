pkgname = "tl-expected"
pkgver = "1.3.1"
pkgrel = 0
build_style = "cmake"
configure_args = ["-DEXPECTED_ENABLE_TESTS=ON"]
hostmakedepends = ["cmake", "ninja", "pkgconf"]
checkdepends = ["catch2-devel"]
pkgdesc = "C++11/14/17 std::expected with functional-style extensions"
license = "CC0-1.0"
url = "https://github.com/TartanLlama/expected"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "9a04f4f472fbb5c30bf60402f1ca626c4a76987f867978d0b8a35d7ab3fb8fe7"
# header-only library
options = ["!autosplit"]


def post_extract(self):
    # replace FetchContent catch2 v2 with system catch2 v3
    cmake = self.cwd / "CMakeLists.txt"
    head, sep, rest = cmake.read_text().partition("include(FetchContent)")
    if sep:
        _, _, tail = rest.partition("FetchContent_MakeAvailable(catch2)")
        text = f"{head}find_package(Catch2 3 REQUIRED){tail}"
        text = text.replace("Catch2::Catch2", "Catch2::Catch2WithMain")
        cmake.write_text(text)

    for f in (self.cwd / "tests").glob("*.cpp"):
        src = f.read_text()
        src = src.replace("#define CATCH_CONFIG_MAIN", "")
        src = src.replace(
            "<catch2/catch.hpp>", "<catch2/catch_test_macros.hpp>"
        )
        f.write_text(src)


def post_install(self):
    self.install_license("COPYING")
    self.install_dir("usr/include")
    self.install_files("include/tl", "usr/include")
    self.install_dir("usr/lib/pkgconfig")
    (self.destdir / "usr/lib/pkgconfig/tl-expected.pc").write_text(
        f"prefix=/usr\n"
        f"includedir=${{prefix}}/include\n\n"
        f"Name: tl-expected\n"
        f"Description: {pkgdesc}\n"
        f"Version: {pkgver}\n"
        f"Cflags: -I${{includedir}}\n"
    )
