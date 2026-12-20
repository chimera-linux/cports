pkgname = "libcdr"
pkgver = "0.1.11"
pkgrel = 0
build_style = "gnu_configure"
configure_args = ["--disable-debug"]
make_dir = "."
hostmakedepends = ["pkgconf", "automake", "slibtool"]
makedepends = ["lcms2-devel", "icu-devel", "librevenge-devel", "boost-devel"]
pkgdesc = "Corel Draw format importer library"
license = "MPL-2.0"
url = "https://wiki.documentfoundation.org/DLP/Libraries/libcdr"
source = f"http://dev-www.libreoffice.org/src/libcdr/libcdr-{pkgver}.tar.xz"
sha256 = "63943c9777deab7c67cb82d117e7d68f712239469bedf053e1baea96fd484b2d"


@split("progs")
def _(self):
    return self.default_progs()


@split("devel")
def _(self):
    self.depends += ["boost-devel"]

    return self.default_devel()
