pkgname = "crispy-doom"
pkgver = "7.2"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepends = ["automake", "pkgconf"]
makedepends = [
    "libpng-devel",
    "libsamplerate-devel",
    "sdl2-compat-devel",
    "sdl2_mixer-devel",
    "sdl2_net-devel",
]
pkgdesc = "Limit-removing enhanced-resolution Doom source port"
license = "GPL-2.0-or-later"
url = "https://github.com/fabiangreffrath/crispy-doom"
source = f"{url}/archive/crispy-doom-{pkgver}.tar.gz"
sha256 = "8fc243bd8c29a17f7e25b5dc367ef93e4d727955d7f731ee4d743eb32445b74c"
hardening = ["vis", "!cfi", "!int"]
