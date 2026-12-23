pkgname = "libsodium"
pkgver = "1.0.23"
pkgrel = 0
build_style = "gnu_configure"
configure_args = ["lt_cv_prog_compiler_static_works=yes"]
hostmakedepends = ["automake", "libtool", "pkgconf"]
pkgdesc = "Modern and easy-to-use crypto library"
license = "ISC"
url = "https://libsodium.org"
source = f"https://download.libsodium.org/libsodium/releases/libsodium-{pkgver}.tar.gz"
sha256 = "7a43b97568d3a6b6dbfe1ccef8f13a7a0a04d8ec06499c0353014d5bfe47adf4"
hardening = ["vis", "!cfi"]


def post_install(self):
    self.install_license("LICENSE")


@split("devel")
def _(self):
    return self.default_devel()
