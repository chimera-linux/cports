pkgname = "neon"
pkgver = "0.37.1"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--with-expat",
    "--with-ssl",
    "--with-ca-bundle=/etc/ssl/certs/ca-certificates.crt",
    "--without-gssapi",
    "--enable-shared",
    "--enable-threadsafe-ssl=posix",
    "--disable-static",
    "--disable-nls",
]
configure_gen = ["./autogen.sh"]
make_dir = "."
make_check_args = ["-j1"]
hostmakedepends = [
    "automake",
    "libtool",
    "perl",
    "pkgconf",
    "xmlto",
]
makedepends = [
    "libexpat-devel",
    "libproxy-devel",
    "openssl4-devel",
    "zlib-ng-compat-devel",
]
depends = ["ca-certificates"]
pkgdesc = "HTTP and WebDAV client library"
license = "LGPL-2.0-or-later"
url = "https://notroj.github.io/neon"
source = f"{url}/neon-{pkgver}.tar.gz"
sha256 = "a99b7262525a454d1065cf76dd17240fd808dfc4ef15636990ff83a5d0d9e740"


@split("devel")
def _(self):
    return self.default_devel()
