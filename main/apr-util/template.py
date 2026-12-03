pkgname = "apr-util"
pkgver = "1.6.6"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--with-apr=/usr",
    "--with-crypto",
    "--with-pgsql",
    "--with-openssl",
    "--with-sqlite3",
    "--without-ldap",
    "--without-gdbm",
    "--without-berkeley-db",
]
configure_gen = []  # stupid broken autotools
hostmakedepends = ["apr-devel", "libtool", "pkgconf"]
makedepends = [
    "apr-devel",
    "libexpat-devel",
    "openssl3-devel",
    "postgresql16-client-devel",
    "sqlite-devel",
    "unixodbc-devel",
    "zlib-ng-compat-devel",
]
pkgdesc = "Apache Portable Runtime utility library"
license = "Apache-2.0"
url = "https://apr.apache.org"
source = f"https://archive.apache.org/dist/apr/apr-util-{pkgver}.tar.gz"
sha256 = "acd5f38440eda830e40c4fe35c2a6b8119493cfdba9c9d73d985c317beb4e4f8"
# not even once
options = ["!cross"]


def post_install(self):
    # static module junk
    for slib in self.find(self.destdir, "*.a"):
        self.rm(slib)


def _gen_subp(name, desc, iif):
    @split(name)
    def _(self):
        self.subdesc = f"{desc} module"
        self.depends = [self.parent]
        self.install_if = [self.parent, iif]

        return [f"usr/lib/apr-util-1/*{name}*"]


for _pname, _pdesc, _piif in [
    ("odbc", "ODBC", "unixodbc-libs"),
    ("pgsql", "PostgreSQL", "postgresql-runtime"),
    ("sqlite", "SQLite", "sqlite"),
]:
    _gen_subp(_pname, _pdesc, _piif)


@split("devel")
def _(self):
    self.depends += ["libexpat-devel"]

    return self.default_devel()
