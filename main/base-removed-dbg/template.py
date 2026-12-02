pkgname = "base-removed-dbg"
pkgver = "1.0"
pkgrel = 31
build_style = "meta"
provides = []
pkgdesc = "Removed debug packages"
license = "custom:meta"
url = "https://chimera-linux.org"
options = ["empty"]

for _pkg in [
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
    "libtspi",
    "libwbclient",
    "pam_elogind",
    "pam_winbind",
]:
    provides += [f"{_pkg}-dbg=9999"]
