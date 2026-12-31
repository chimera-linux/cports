pkgname = "perl-image-exiftool"
pkgver = "13.68"
pkgrel = 0
build_style = "perl_module"
hostmakedepends = ["perl"]
makedepends = ["perl"]
depends = ["perl"]
pkgdesc = "Perl module for editing exif metadata"
license = "Artistic-1.0-Perl OR GPL-1.0-or-later"
url = "https://exiftool.org"
source = f"$(CPAN_SITE)/Image/EXIFTOOL/Image-ExifTool-{pkgver}.tar.gz"
sha256 = "5924f8d1c12f1ac2327eaa0fc59516506d3ae14fdaf5e691b025a0946c2453ef"


@split("progs")
def _(self):
    self.depends += [self.parent]
    self.renames = ["exiftool"]

    return self.default_progs()
