pkgname = "cmus"
pkgver = "2.13.1"
pkgrel = 0
build_style = "configure"
configure_args = [
    "prefix=/usr",
    "CONFIG_ALSA=n",
    "CONFIG_OSS=n",
    "CONFIG_MPRIS=y",
    "CONFIG_FFMPEG=y",
    "CONFIG_FLAC=y",
    "CONFIG_CDDB=y",
    "CONFIG_CDIO=y",
    "CONFIG_MODPLUG=y",
    "CONFIG_PULSE=y",
    "CONFIG_SAMPLERATE=y",
    "CONFIG_VORBIS=y",
    "CONFIG_OPUS=y",
    "CONFIG_JACK=y",
    "CONFIG_WAVPACK=y",
]
hostmakedepends = ["pkgconf", "bash"]
makedepends = [
    "elogind-devel",
    "faad2-devel",
    "ffmpeg-devel",
    "flac-devel",
    "libcddb-devel",
    "libcdio-paranoia-devel",
    "libmodplug-devel",
    "libpulse-devel",
    "libsamplerate-devel",
    "libvorbis-devel",
    "linux-headers",
    "ncurses-devel",
    "opusfile-devel",
    "pipewire-jack-devel",
    "wavpack-devel",
]
pkgdesc = "Console music player"
license = "GPL-2.0-or-later"
url = "https://cmus.github.io"
source = f"https://github.com/cmus/cmus/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "b328827cfbb683e645d236d58d633127a2ed3eb703377151b18ad8a66b1f6837"
# no tests
options = ["!check"]


def init_configure(self):
    self.configure_args += [
        "HOSTCC=" + self.get_tool("CC"),
        "LD=" + self.get_tool("CC"),
    ]
