pkgname = "opensp"
pkgver = "1.5.2"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepends = [
    "automake",
    "bash",
    "gettext-devel",
    "libtool",
    "pkgconf",
    "xmlto",
]
pkgdesc = "SGML utilities"
license = "ICU"
url = "https://openjade.sourceforge.net"
source = f"$(SOURCEFORGE_SITE)/openjade/OpenSP-{pkgver}.tar.gz"
sha256 = "57f4898498a368918b0d49c826aa434bb5b703d2c3b169beb348016ab25617ce"
tool_flags = {"CXXFLAGS": ["-std=gnu++98"]}
hardening = ["!int"]


def post_install(self):
    self.install_license("COPYING")


@split("devel")
def _(self):
    return self.default_devel()
