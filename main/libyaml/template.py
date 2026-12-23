pkgname = "libyaml"
pkgver = "0.2.7"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepends = ["pkgconf", "automake", "libtool"]
pkgdesc = "Fast YAML 1.1 parser and emitter library"
license = "MIT"
url = "https://pyyaml.org/wiki/LibYAML"
source = f"https://github.com/yaml/libyaml/archive/{pkgver}.tar.gz"
sha256 = "7f76964485c67dc4e1537fdfd4ad5c8772bcef501c5451b617e43f831034994e"


def post_install(self):
    self.install_license("License")


@split("devel")
def _(self):
    return self.default_devel()
