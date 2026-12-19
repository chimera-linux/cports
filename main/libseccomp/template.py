# update python-libseccomp alongside this
pkgname = "libseccomp"
pkgver = "2.6.2"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepends = [
    "automake",
    "bash",
    "gperf",
    "gsed",
    "pkgconf",
    "slibtool",
]
makedepends = ["linux-headers"]
pkgdesc = "High level interface to seccomp"
license = "LGPL-2.1-or-later"
url = "https://github.com/seccomp/libseccomp"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "4e3dfa94dfc4c2aa21e5e707e5bfebc87063f2461b1d22f84e9d1ed507db7e4b"
# prevent a bunch of pain
exec_wrappers = [("/usr/bin/gsed", "sed")]


@split("devel")
def _(self):
    self.depends += ["linux-headers"]

    return self.default_devel()
