pkgname = "base-removed-dbg"
pkgver = "1.0"
pkgrel = 32
build_style = "meta"
provides = []
pkgdesc = "Removed debug packages"
license = "custom:meta"
url = "https://chimera-linux.org"
options = ["empty"]

for _pkg in [
    "libcryptsetup",
    "libecpg",
    "libelogind",
    "libgdm",
    "libgs",
    "libibus",
    "libldns",
    "libnss_winbind",
    "libpq",
    "libsmbclient",
    "libtspi",
    "libwbclient",
    "pam_elogind",
    "pam_winbind",
]:
    provides += [f"{_pkg}-dbg=9999"]
