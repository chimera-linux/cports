pkgname = "openssl4"
pkgver = "4.1.1"
pkgrel = 0
build_style = "configure"
configure_script = "Configure"
configure_args = [
    "--prefix=/usr",
    "--openssldir=/etc/ssl",
    "--libdir=lib",
    "enable-ktls",
    "shared",
    "-Wa,--noexecstack",
]
make_install_args = ["MANSUFFIX=ssl"]
make_check_target = "test"
make_check_args = [
    "TESTS="
    # XXX: with ktls enabled this fails if the running env can't utilise it
    + "-test_afalg"
    # FIXME: broken now for some reason and the test server hangs
    + " -test_quic*"
    # flaky on ppc64le
    + " -test_key_share"
    + " -test_sslrecords"
    + " -test_sslsigalgs"
]
hostmakedepends = ["pkgconf-lite", "perl"]
renames = ["openssl"]
pkgdesc = "Toolkit for Secure Sockets Layer and Transport Layer Security"
license = "Apache-2.0"
url = "https://www.openssl.org"
source = f"https://github.com/openssl/openssl/releases/download/openssl-{pkgver}/openssl-{pkgver}.tar.gz"
sha256 = "cb6a1080edd2f71fd0cf785d57df479fe67998aa166151f407cb50e50db8fc62"
compression = "deflate"
# the codebase is not LTO-ready:
# https://github.com/openssl/openssl/issues/18663
# https://github.com/openssl/openssl/issues/22854
options = ["bootstrap", "etcfiles", "!lto"]

if self.stage > 0:
    makedepends = ["linux-headers"]
else:
    configure_args += ["no-asm"]

match self.profile.arch:
    case "x86_64":
        configure_args += ["enable-ec_nistp_64_gcc_128", "linux-x86_64"]
    case "aarch64" | "ppc64le" | "ppc64" | "ppc":
        configure_args += [f"linux-{self.profile.arch}"]
    case "riscv64" | "loongarch64":
        configure_args += [f"linux64-{self.profile.arch}"]
    case "armhf" | "armv7":
        configure_args += ["linux-armv4"]
    case _:
        broken = f"Unknown CPU architecture: {self.profile.arch}"


def pre_configure(self):
    self.configure_args += self.get_cflags()
    self.configure_args += self.get_ldflags()


def build(self):
    self.make.invoke("depend")
    self.make.build(["MAKEDEPPROG=" + self.get_tool("CC")])


def init_check(self):
    self.env["HARNESS_JOBS"] = str(self.make_jobs)


@split("legacy")
def _(self):
    self.subdesc = "legacy provider"
    self.renames = ["openssl-legacy"]
    # it used to be installed in libs
    self.replaces = ["openssl3-libs"]
    self.install_if = [self.with_pkgver("openssl4-libs")]

    return ["usr/lib/ossl-modules"]


@split("libs")
def _(self):
    return self.default_libs()


@split("devel")
def _(self):
    self.renames = ["openssl-devel"]

    return self.default_devel()
