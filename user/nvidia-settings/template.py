pkgname = "nvidia-settings"
pkgver = "620.85.02"
pkgrel = 0
archs = ["aarch64", "x86_64"]
build_style = "makefile"
make_install_args = ["-j1", "DO_STRIP="]
make_use_env = True
hostmakedepends = ["pkgconf"]
makedepends = [
    "gtk+3-devel",
    "libglvnd-devel",
    "libvdpau-devel",
    "libx11-devel",
    "libxv-devel",
    "libxxf86vm-devel",
    "vulkan-loader-devel",
]
pkgdesc = "NVIDIA settings utility"
license = "GPL-2.0-or-later"
url = "https://www.nvidia.com/en-us/drivers/unix"
source = f"https://github.com/NVIDIA/nvidia-settings/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "f5b392befec663259d840920b2bf8d09c715a0d227245b03f1215227ec97cb77"
tool_flags = {"CFLAGS": ["-Wno-single-bit-bitfield-constant-conversion"]}
# no test suite
options = ["!check"]


def post_install(self):
    self.install_file(
        "doc/nvidia-settings.png", "usr/share/icons/hicolor/128x128/apps"
    )
    self.install_file("doc/nvidia-settings.desktop", "usr/share/applications")
