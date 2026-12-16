pkgname = "kinfocenter"
pkgver = "6.8.4"
pkgrel = 0
build_style = "cmake"
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "gettext",
    "ninja",
    "pkgconf",
]
makedepends = [
    "kauth-devel",
    "kcmutils-devel",
    "kconfig-devel",
    "kcoreaddons-devel",
    "kdoctools-devel",
    "ki18n-devel",
    "kio-devel",
    "kirigami-addons-devel",
    "libusb-devel",
    "qt6-qtbase-devel",
    "qt6-qtgraphs-devel",
    # TODO: SeleniumWebDriverATSPI? (GUI accessibility tests)
]
depends = ["kdeclarative", "qt6-qtgraphs", "systemsettings"]
pkgdesc = "Utility providing information about your system"
license = "GPL-2.0-or-later AND LGPL-2.1-or-later"
url = "https://invent.kde.org/plasma/kinfocenter"
source = f"$(KDE_SITE)/plasma/{pkgver}/kinfocenter-{pkgver}.tar.xz"
sha256 = "42a806cf7c70a0c8c205d9a77664596f554c4003027a2718d2939057b51198a0"
# symlink to systemsettings, runtime dep provided
broken_symlinks = ["usr/bin/kinfocenter"]
hardening = ["vis"]


@split("meta")
def _(self):
    self.subdesc = "recommends package"
    self.install_if = [self.parent]
    self.depends = [
        # basic
        "plasma-systemmonitor",
        # devices
        "libpulse-progs",
        "cmd:lscpu!util-linux-lscpu",
        "aha",
        "fwupd",
        "pciutils",
        "lm-sensors",
        # graphics
        "clinfo",
        "libva-utils",
        "mesa-demos-core",
        "vulkan-tools",
        "wayland-utils",
        "qt6-qttools-qdbus",
        "xdpyinfo",
    ]
    self.options = ["empty"]
    if self.rparent.profile.arch in ["aarch64", "riscv64", "x86_64"]:
        self.depends += ["dmidecode"]

    return []
