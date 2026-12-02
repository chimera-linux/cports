pkgname = "base-removed-dbg"
pkgver = "1.0"
pkgrel = 29
build_style = "meta"
provides = []
pkgdesc = "Removed debug packages"
license = "custom:meta"
url = "https://chimera-linux.org"
options = ["empty"]

for _pkg in [
    "libbtrfs",
    "libbtrfsutil",
    "libbzip3",
    "libcdparanoia",
    "libcryptsetup",
    "libecpg",
    "libelogind",
    "libflac",
    "libgdm",
    "libgirepository",
    "libgs",
    "libibus",
    "libldns",
    "libmagick",
    "libmagick-perl",
    "libnss_winbind",
    "libnuma",
    "libpkgconf",
    "libplist++",
    "libpq",
    "libpytalloc-util",
    "librtmp",
    "libsane",
    "libsensors",
    "libsmbclient",
    "libsquashfs",
    "libsysfs",
    "libtotem-plparser-mini",
    "libtspi",
    "libwbclient",
    "libwget",
    "nfs-server",
    "pam_cgroup",
    "pam_elogind",
    "pam_winbind",
    "projucer",
    "python-opencolorio",
]:
    provides += [f"{_pkg}-dbg=9999"]
