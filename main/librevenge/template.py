pkgname = "librevenge"
pkgver = "0.0.7"
pkgrel = 0
build_style = "gnu_configure"
configure_args = ["--disable-werror", "--disable-static"]
make_dir = "."
hostmakedepends = ["pkgconf", "automake", "slibtool"]
makedepends = ["boost-devel", "zlib-ng-compat-devel", "cppunit-devel"]
pkgdesc = "Library for reverse engineered format filters"
license = "MPL-2.0"
url = "https://sourceforge.net/p/libwpd/librevenge"
source = f"$(SOURCEFORGE_SITE)/libwpd/librevenge-{pkgver}.tar.xz"
sha256 = "8ffaf60e29ba53a2becb662502987044d718cd5a79ee0dee173a8839b0f31360"


@split("devel")
def _(self):
    self.depends += makedepends

    return self.default_devel()
