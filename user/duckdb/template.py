pkgname = "duckdb"
pkgver = "2.0.1"
pkgrel = 0
# https://duckdblabs.com/community_support_policy/
archs = ["aarch64", "x86_64"]
build_style = "cmake"
configure_args = [
    "-DCMAKE_BUILD_TYPE=Release",
    f"-DOVERRIDE_GIT_DESCRIBE=v{pkgver}",
    "-DENABLE_JEMALLOC=OFF",
    "-DMUSL_ENABLED=ON",
    "-DBUILD_EXTENSIONS='autocomplete;icu;json;parquet'",
    "-DLINK_CORE_EXTENSIONS=1",
]
hostmakedepends = ["cmake", "ninja", "pkgconf", "python"]
makedepends = ["openssl4-devel"]
pkgdesc = "High-performance analytical database system"
license = "MIT"
url = "https://duckdb.org"
source = f"https://github.com/duckdb/duckdb/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "1deae9d4917bd069c46c25c6ddbe51a2ef06cc7c12e6a10132af4fa0fb834a14"
# tests take an eternity and are intermittently flaky and also not rerunnable
# recheck upon updates but don't enable for builders
options = ["!check"]


match self.profile.arch:
    case "x86_64":
        configure_args += ["-DDUCKDB_EXPLICIT_PLATFORM=linux_amd64_musl"]
    case "aarch64":
        configure_args += ["-DDUCKDB_EXPLICIT_PLATFORM=linux_arm64_musl"]


def post_install(self):
    self.install_license("LICENSE")


def check(self):
    self.do("./build/test/unittest", "*")


@split("devel")
def _(self):
    self.depends += [self.parent]

    return self.default_devel()
