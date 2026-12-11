pkgname = "openldap"
pkgver = "2.7.2"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--disable-debug",
    "--disable-slapd",
    "--disable-sql",
    "--disable-static",
    "--disable-versioning",
    "--disable-wt",
    "--enable-backends=mod",
    "--enable-crypt",
    "--enable-dynamic",
    "--enable-modules",
    "--enable-overlays=mod",
    "--enable-rlookups",
    "--enable-spasswd",
    "--enable-syslog",
    "--with-cyrus-sasl",
    "--with-tls=openssl",
]
hostmakedepends = [
    "automake",
    "libtool",
    "mandoc",
    "pkgconf",
]
makedepends = [
    "libevent-devel",
    "libsasl-devel",
    "libsodium-devel",
    "libtool-devel",
    "openssl4-devel",
]
pkgdesc = "FOSS implementation of the Lightweight Directory Access Protocol"
license = "OLDAP-2.8"
url = "https://www.openldap.org"
source = (
    f"{url}/software/download/OpenLDAP/openldap-release/openldap-{pkgver}.tgz"
)
sha256 = "aad731aa22118ff327b9b4ddfc4b6f18ef9476586205da88a532e90940b523d2"
options = ["etcfiles"]


def post_install(self):
    self.install_license("LICENSE")


@split("libs")
def _(self):
    return self.default_libs()


@split("devel")
def _(self):
    self.depends += ["libsasl-devel"]
    return self.default_devel()
