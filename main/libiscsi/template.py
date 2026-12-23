pkgname = "libiscsi"
pkgver = "1.20.3"
pkgrel = 0
build_style = "gnu_configure"
configure_args = ["--disable-werror"]
configure_gen = ["./autogen.sh"]
make_dir = "."
hostmakedepends = ["automake", "libtool", "pkgconf"]
makedepends = ["linux-headers", "libgcrypt-devel"]
pkgdesc = "ISCSI client library and utilities"
license = "LGPL-2.1-or-later AND GPL-2.0-or-later"
url = "https://github.com/sahlberg/libiscsi"
source = f"{url}/archive/{pkgver}.tar.gz"
sha256 = "212f6e1fd8e7ddb4b02208aafc6de600f6f330f40359babeefdd83b0c79d47a1"
tool_flags = {"CFLAGS": ["-Wno-strict-prototypes"]}


@split("devel")
def _(self):
    return self.default_devel()
