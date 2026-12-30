pkgname = "partclone"
pkgver = "0.3.56"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--enable-extfs",
    "--enable-fat",
    "--enable-btrfs",
    "--enable-ncursesw",
    "--enable-exfat",
    "--enable-f2fs",
    "--enable-minix",
    "--enable-nilfs2",
    "--enable-ntfs",
    "--enable-xfs",
    "--enable-zfs",
]
hostmakedepends = [
    "automake",
    "docbook-xsl",
    "gettext-devel",
    "gm4",
    "libtool",
    "libxslt-progs",
    "pkgconf",
]
makedepends = [
    "bash",
    "e2fsprogs-devel",
    "lz4-devel",
    "ncurses-devel",
    "ncurses-libtinfo-devel",
    "nilfs-utils-devel",
    "ntfs-3g-devel",
    "openssl4-devel",
    "userspace-rcu-devel",
    "util-linux-uuid-devel",
    "xxhash-devel",
    "zlib-ng-compat-devel",
    "zstd-devel",
]
pkgdesc = "Software for partition imaging and cloning"
license = "GPL-2.0-only"
url = "https://partclone.org"
source = f"https://github.com/Thomas-Tsai/partclone/releases/download/{pkgver}/partclone_{pkgver}.orig.tar.gz"
sha256 = "6240cddded1be0bf8aa344f192ef9a0a09c9a2f7d9c4fa45918ba9ec9e73c816"
hardening = ["vis", "cfi"]


def post_install(self):
    # bash completion is named a generic "partclone" which cports doesn't like
    # needs to be named after an executable
    self.rename(
        "usr/share/bash-completion/completions/partclone", "partclone.info"
    )
