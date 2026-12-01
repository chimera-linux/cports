pkgname = "zxcvbn-c"
pkgver = "2.7"
pkgrel = 0
build_style = "makefile"
make_install_args = ["LIBDIR=/usr/lib"]
make_check_target = "test"
pkgdesc = "Password strength estimator"
license = "MIT"
url = "https://github.com/tsyrogit/zxcvbn-c"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "0548647d8cda5c0d52e6e00cd6896005f2813869f9ed93c245536129e3bd3f4b"


def post_install(self):
    self.uninstall("usr/share/zxcvbn/zxcvbn.dict")
    self.install_license("LICENSE.txt")


@split("devel")
def _(self):
    return self.default_devel(extra=["usr/bin/zxcvbn-dictgen"])
