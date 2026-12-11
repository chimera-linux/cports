pkgname = "tpm2-openssl"
pkgver = "1.3.1_rc1"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepends = [
    "autoconf-archive",
    "automake",
    "libtool",
    "pkgconf",
]
makedepends = [
    "openssl4-devel",
    "tpm2-tss-devel",
]
pkgdesc = "OpenSSL provider for TPM2 integration"
license = "BSD-3-Clause"
url = "https://github.com/tpm2-software/tpm2-openssl"
source = f"{url}/archive/refs/tags/{pkgver.replace('_', '-')}.tar.gz"
sha256 = "7237d09415ec30f2ed4c746d20d42eaa7fc55cb7f825e05cf61a45927779521c"
# requires a TPM2 device (not in the sandbox) or simulator (not packaged)
options = ["!check"]


def post_prepare(self):
    with open(self.cwd / "VERSION", "w") as f:
        f.write(pkgver)


def post_install(self):
    self.install_license("LICENSE")
