pkgname = "obs-pipewire-audio-capture"
pkgver = "1.2.2"
pkgrel = 0
build_style = "cmake"
hostmakedepends = [
    "cmake",
    "ninja",
    "pkgconf",
]
makedepends = [
    "obs-studio-devel",
    "pipewire-devel",
    "simde",
]
pkgdesc = "OBS plugin for capturing device and application audio using pipewire"
license = "GPL-2.0-or-later"
url = "https://obsproject.com/forum/resources/pipewire-audio-capture.1458"
source = f"https://github.com/dimtpap/obs-pipewire-audio-capture/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "c1e3c5aa1b4c24be9ff5c3c176e48ebb1f170ed4af865d647f2f0ab13aad72a1"
hardening = ["vis", "!cfi"]
