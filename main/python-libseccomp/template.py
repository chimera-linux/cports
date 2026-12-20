# update libseccomp alongside this
pkgname = "python-libseccomp"
pkgver = "2.6.2"
pkgrel = 1
build_wrksrc = "src/python"
build_style = "python_pep517"
make_build_env = {"VERSION_RELEASE": pkgver}
hostmakedepends = [
    "python-build",
    "python-cython",
    "python-installer",
    "python-setuptools",
]
makedepends = [
    "libseccomp-devel",
    "linux-headers",
    "python-devel",
]
pkgdesc = "High level interface to seccomp"
subdesc = "python bindings"
license = "LGPL-2.1-or-later"
url = "https://github.com/seccomp/libseccomp"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "4e3dfa94dfc4c2aa21e5e707e5bfebc87063f2461b1d22f84e9d1ed507db7e4b"
# no tests
options = ["!check"]
