pkgname = "cde"
pkgver = "2.5.3"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--without-utmp-file",
    "--without-wtmp-file",
    "ac_cv_path_CPP_PROGRAM=/usr/bin/clang-cpp",
]
make_dir = "."
hostmakedepends = [
    "automake",
    "bdftopcf",
    "byacc",
    "flex",
    "libtool",
    "mkfontscale",
    "mksh",
    "motif-devel",
    "opensp",
    "rpcsvc-proto",
    "sessreg",
    "xrdb",
]
makedepends = [
    "libice-devel",
    "libjpeg-turbo-devel",
    "libpng-devel",
    "libsm-devel",
    "libtirpc-devel",
    "libx11-devel",
    "libxau-devel",
    "libxaw-devel",
    "libxext-devel",
    "libxinerama-devel",
    "libxpm-devel",
    "libxrandr-devel",
    "libxrender-devel",
    "libxscrnsaver-devel",
    "libxt-devel",
    "linux-headers",
    "linux-pam-devel",
    "lmdb-devel",
    "motif-devel",
    "tcl-devel",
    "xbitmaps",
]
depends = [
    "chimerautils-extra",
    "mksh",
    "rpcbind",
    "rpcsvc-proto",
    "sessreg",
    "xrdb",
]
pkgdesc = "Cursed Desktop Environment"
license = "LGPL-2.1-or-later"
url = "https://sourceforge.net/projects/cdesktopenv"
source = f"$(SOURCEFORGE_SITE)/cdesktopenv/cde-{pkgver}.tar.gz"
sha256 = "2b58c08ebf0a6bb9d4a32191cd25e204f5d8cba81bccaa36fc72f5c4aa979854"
# just clang being anal about attribute noreturn
tool_flags = {
    "CFLAGS": ["-Wno-incompatible-pointer-types"],
    # wonky linkage
    "LDFLAGS": ["-Wl,--no-as-needed"],
}
file_modes = {
    "usr/bin/dtappgather": ("root", "root", 0o4755),
    # strip suid
    "usr/bin/dtmail": ("root", "root", 0o755),
    "usr/bin/dtterm": ("root", "root", 0o755),
}
hardening = ["!int"]
# needs special linking arrangement
options = ["!check", "etcfiles"]


def post_install(self):
    self.rename("usr/bin/Xsession", "startcde")
    self.rename("etc/pam.d", "usr/lib/pam.d", relative=False)


@split("devel")
def _(self):
    return self.default_devel()
