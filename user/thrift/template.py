pkgname = "thrift"
pkgver = "0.25.0"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DWITH_AS3=OFF",
    "-DBUILD_SHARED_LIBS=ON",
    "-DWITH_JAVA=OFF",
    "-DWITH_JAVASCRIPT=OFF",
    "-DWITH_NODEJS=OFF",
    "-DWITH_PYTHON=OFF",
    # broken with llvm23
    "-DBUILD_TESTING=OFF",
]
# some tests need net, skipped by alpine linux as well
make_check_args = [
    "-E",
    "StressTestConcurrent|\
StressTestNonBlocking|\
testapplicationexception|\
testbinaryprotocol|\
testbufferedtransport|\
testcompactprotocol|\
testdebugproto|\
testfdtransport|\
testframedtransport|\
testsimpleserver|\
testthriftbinaryreadcheck|\
testthriftbufferedreadcheck|\
testthriftframedreadcheck|\
testthriftfdreadcheck|\
testthriftcompactreadcheck|\
testtransportsocket|\
testzlibtransport|\
testthrifttestzlibclient",
]
hostmakedepends = ["bison", "cmake", "flex", "ninja", "pkgconf"]
makedepends = [
    "boost-devel",
    "glib-devel",
    "libevent-devel",
    "openssl4-devel",
    "zlib-ng-compat-devel",
]
pkgdesc = "Scalable cross-language services framework for IPC/RPC"
subdesc = "compiler"
license = "Apache-2.0"
url = "https://thrift.apache.org"
source = f"https://github.com/apache/thrift/archive/v{pkgver}.tar.gz"
sha256 = "f6aa5fadd01320e17c73e0c1f3b22c858bd235fe5214a5dd9cd5c830822c4529"


@split("devel")
def _(self):
    return self.default_devel()


@split("glib-libs")
def _(self):
    self.subdesc = "Thrift C glib library"
    return ["usr/lib/libthrift_*glib*.so.*"]


@split("libs")
def _(self):
    return self.default_libs()
