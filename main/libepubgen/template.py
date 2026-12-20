pkgname = "libepubgen"
pkgver = "0.1.2"
pkgrel = 0
build_style = "gnu_configure"
make_dir = "."
hostmakedepends = ["pkgconf", "automake", "slibtool"]
makedepends = ["librevenge-devel", "boost-devel", "libxml2-devel"]
checkdepends = ["cppunit-devel"]
pkgdesc = "EPUB generator for librevenge"
license = "MPL-2.0"
url = "https://sourceforge.net/projects/libepubgen"
source = f"$(SOURCEFORGE_SITE)/libepubgen/libepubgen-{pkgver}/libepubgen-{pkgver}.tar.xz"
sha256 = "196c4bf9380463a3b40eb82c7dbf8a8b6a954987b4abbefe55467c215996eb7e"


@split("devel")
def _(self):
    return self.default_devel()
