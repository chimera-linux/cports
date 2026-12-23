pkgname = "libmodplug"
pkgver = "0.8.9.2"
pkgrel = 0
build_style = "gnu_configure"
configure_args = ["--enable-static"]
hostmakedepends = ["pkgconf", "automake", "libtool"]
pkgdesc = "MOD playing library"
license = "custom:none"
url = "http://modplug-xmms.sourceforge.net"
source = f"$(SOURCEFORGE_SITE)/modplug-xmms/libmodplug-{pkgver}.tar.gz"
sha256 = "e4d9cb46da78a639d6eadb4ff3ab955f68c3099579b5310af64b37091e28957e"


@split("devel")
def _(self):
    return self.default_devel()
