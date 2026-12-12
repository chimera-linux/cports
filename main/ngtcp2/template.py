pkgname = "ngtcp2"
pkgver = "1.26.0"
pkgrel = 0
build_style = "gnu_configure"
configure_args = ["--with-gnutls", "--with-openssl"]
hostmakedepends = [
    "automake",
    "pkgconf",
    "slibtool",
]
makedepends = ["gnutls-bootstrap", "openssl3-devel"]
pkgdesc = "C IETF QUIC protocol implementation"
license = "MIT"
url = "https://github.com/ngtcp2/ngtcp2"
source = f"{url}/releases/download/v{pkgver}/ngtcp2-{pkgver}.tar.xz"
sha256 = "7804aa0fa1c39942ba322a90805824c37231f7675b08d0c3cc4332858a7b085e"


def post_install(self):
    self.install_license("COPYING")


@split("devel")
def _(self):
    return self.default_devel()


# projects explicitly link against crypto helpers of their choice
# so no install_if shenanigans or anything like that
@split("crypto-gnutls")
def _(self):
    self.subdesc = "GnuTLS helper"

    return ["usr/lib/libngtcp2_crypto_gnutls.so.*"]


@split("crypto-ossl")
def _(self):
    self.subdesc = "OpenSSL helper"

    return ["usr/lib/libngtcp2_crypto_ossl.so.*"]
