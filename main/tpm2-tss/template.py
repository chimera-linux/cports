pkgname = "tpm2-tss"
pkgver = "4.2.3"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--enable-unit",
    "--runstatedir=/run",
    "--with-crypto=ossl",
    "--with-tctidefaultmodule=device",
    "--with-tctidefaultconfig=/dev/tpmrm0",
]
hostmakedepends = [
    "autoconf-archive",
    "automake",
    "cmocka",
    "perl",
    "pkgconf",
    "slibtool",
]
makedepends = [
    "cmocka-devel",
    "curl-devel",
    "json-c-devel",
    "libftdi1-devel",
    "libusb-bootstrap",
    "linux-headers",
    "openssl4-devel",
    "util-linux-uuid-devel",
]
pkgdesc = "Implementation of TCG TPM2"
license = "BSD-2-Clause"
url = "https://github.com/tpm2-software/tpm2-tss"
source = f"{url}/releases/download/{pkgver}/tpm2-tss-{pkgver}.tar.gz"
sha256 = "8c383fca3ccc1c37c4103ecc7b10e8bfad5663bd4968237d02e9fd8367c8dae5"
options = ["etcfiles"]


def post_install(self):
    self.install_license("LICENSE")


@split("devel")
def _(self):
    return self.default_devel()
