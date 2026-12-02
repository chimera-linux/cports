pkgname = "ntfs-3g"
pkgver = "2026.11.30"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--exec-prefix=/usr",
    "--sbin=/usr/bin",
    "--disable-static",
    "--disable-quarantined",
    "--enable-crypto",
    "--enable-extras",
    "--enable-posix-acls",
    "--enable-xattr-mappings",
    "--with-fuse=internal",
]
hostmakedepends = ["pkgconf", "automake", "libtool"]
makedepends = [
    "gnutls-devel",
    "libgcrypt-devel",
    "linux-headers",
    "util-linux-uuid-devel",
]
depends = ["fuse"]
pkgdesc = "NTFS FUSE driver and tools"
license = "GPL-2.0-or-later AND LGPL-2.0-or-later"
url = "https://github.com/tuxera/ntfs-3g"
source = f"https://tuxera.com/opensource/ntfs-3g_ntfsprogs-{pkgver}.tgz"
sha256 = "ef7162b8a94dc1a718d6e1e035345ae5ab96e8fa662b08ffccf06dd46baded43"


def pre_install(self):
    self.install_link("sbin", "usr/bin")


def post_install(self):
    self.install_link("usr/bin/mount.ntfs", "ntfs-3g")
    self.uninstall("usr/share/man/man8/ntfsfallocate.8")
    self.uninstall("sbin")


@split("libs")
def _(self):
    self.renames = ["libntfs-3g"]

    return self.default_libs()


@split("devel")
def _(self):
    self.renames = ["libntfs-3g-devel"]

    return self.default_devel()
