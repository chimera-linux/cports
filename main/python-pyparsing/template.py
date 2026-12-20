pkgname = "python-pyparsing"
pkgver = "3.3.4"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-flit_core",
    "python-installer",
]
depends = ["python"]
pkgdesc = "Python parsing module"
license = "MIT"
url = "https://github.com/pyparsing/pyparsing"
source = f"{url}/archive/{pkgver}.tar.gz"
sha256 = "7eeea58ae8ac906f32170db65838e3854541f556d2e174b33a096cdc2ef40aad"
# calls urlopen
options = ["!check"]


def build(self):
    self.do("python", "-m", "flit_core.wheel")


def post_install(self):
    self.install_license("LICENSE")
