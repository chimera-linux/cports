pkgname = "libetonyek"
pkgver = "0.1.15"
pkgrel = 0
build_style = "gnu_configure"
make_dir = "."
hostmakedepends = [
    "automake",
    "pkgconf",
    "slibtool",
]
makedepends = [
    "boost-devel",
    "glm",
    "liblangtag-devel",
    "librevenge-devel",
    "libxml2-devel",
    "mdds",
]
checkdepends = ["cppunit-devel"]
pkgdesc = "Library for Apple Keynote presentations"
license = "MPL-2.0"
url = "https://wiki.documentfoundation.org/DLP/Libraries/libetonyek"
source = (
    f"https://dev-www.libreoffice.org/src/libetonyek/libetonyek-{pkgver}.tar.xz"
)
sha256 = "ba81a37e1be25dcaf73035c4a3cc4787a1e053b3272b2383ed3dec899c6a884f"


def init_configure(self):
    for f in (self.bldroot_path / "usr/include").glob("mdds-*"):
        self.configure_args += ["--with-mdds=" + f.name.removeprefix("mdds-")]


@split("progs")
def _(self):
    return self.default_progs()


@split("devel")
def _(self):
    return self.default_devel()
