pkgname = "lit"
pkgver = "23.1.8"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = [
    "cmd:FileCheck!llvm",
    "cmd:not!llvm",
    "python",
]
pkgdesc = "Software testing tool from LLVM"
license = "Apache-2.0 WITH LLVM-exception AND NCSA"
url = "https://pypi.org/project/lit"
# the pypi source has the correct version instead of 'dev0'
source = f"$(PYPI_SITE)/l/lit/lit-{pkgver}.tar.gz"
sha256 = "4cb9d28d25faf126725220b32fb2a80a308e9c75851f230ad13640caf4026304"
# would need to run with itself (annoying)
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.TXT")
