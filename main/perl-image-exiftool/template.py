pkgname = "perl-image-exiftool"
pkgver = "13.65"
pkgrel = 0
build_style = "perl_module"
hostmakedepends = ["perl"]
makedepends = ["perl"]
depends = ["perl"]
pkgdesc = "Perl module for editing exif metadata"
license = "Artistic-1.0-Perl OR GPL-1.0-or-later"
url = "https://exiftool.org"
source = f"$(CPAN_SITE)/Image/EXIFTOOL/Image-ExifTool-{pkgver}.tar.gz"
sha256 = "bf3b7b3ab7da81a22245f53b77929cddcb1c5d22aeb9d77bb55905e265338b01"


@split("progs")
def _(self):
    self.depends += [self.parent]
    self.renames = ["exiftool"]

    return self.default_progs()
