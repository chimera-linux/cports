pkgname = "swig"
pkgver = "4.5.1"
pkgrel = 0
build_style = "gnu_configure"
# broken
configure_gen = []
hostmakedepends = ["byacc"]
makedepends = ["zlib-ng-compat-devel", "pcre2-devel"]
pkgdesc = "Simplified Wrapper and Interface Generator"
license = "GPL-3.0-or-later"
url = "https://www.swig.org"
source = f"$(SOURCEFORGE_SITE)/swig/swig-{pkgver}.tar.gz"
sha256 = "7fec50b27deddab5455a9633780b6341eddfb96215a7619e93a76eb27178f653"
hardening = ["!vis", "!cfi"]
# broken check target?
options = ["!check"]
