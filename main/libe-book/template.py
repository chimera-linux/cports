pkgname = "libe-book"
pkgver = "0.1.5"
pkgrel = 0
build_style = "gnu_configure"
make_dir = "."
hostmakedepends = [
    "automake",
    "gperf",
    "pkgconf",
    "slibtool",
]
makedepends = [
    "boost-devel",
    "liblangtag-devel",
    "librevenge-devel",
    "libxml2-devel",
]
checkdepends = ["cppunit-devel"]
pkgdesc = "Import reflowable e-book formats"
license = "MPL-2.0"
url = "https://sourceforge.net/projects/libebook"
source = f"$(SOURCEFORGE_SITE)/project/libebook/libe-book-{pkgver}/libe-book-{pkgver}.tar.xz"
sha256 = "ca91df988c43a6742f0f5bd5c70b293b54d570f5b9b7eca7fa0d3bc76308f6f8"


@split("progs")
def _(self):
    return self.default_progs()


@split("devel")
def _(self):
    return self.default_devel()
