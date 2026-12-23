pkgname = "procps"
pkgver = "4.0.8"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--disable-kill",
    "--enable-watch8bit",
    "--disable-modern-top",
    "--without-systemd",
]
hostmakedepends = [
    "automake",
    "gettext-devel",
    "libtool",
    "pkgconf",
]
makedepends = ["ncurses-devel"]
pkgdesc = "Utilities for monitoring your system and its processes"
license = "GPL-2.0-or-later AND LGPL-2.1-or-later"
url = "https://gitlab.com/procps-ng/procps"
source = f"$(SOURCEFORGE_SITE)/procps-ng/Production/procps-ng-{pkgver}.tar.xz"
sha256 = "a809a371a568a35d7d827ab585061e0cea344b2967c3af864cfd3d3ba3c2d0b3"
hardening = ["!vis", "!cfi"]
# dejagnu
options = ["etcfiles", "!check"]


def post_install(self):
    self.install_file(self.files_path / "sysctl.conf", "etc")


@split("devel")
def _(self):
    return self.default_devel()
