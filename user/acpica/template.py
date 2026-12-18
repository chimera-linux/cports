pkgname = "acpica"
pkgver = "20261217"
pkgrel = 0
build_style = "makefile"
# avoid `_FORTIFY_SOURCE` macro redefined
make_build_args = ["NOFORTIFY=TRUE"]
make_use_env = True
hostmakedepends = ["bison", "flex"]
pkgdesc = "Intel ACPI Component Architecture utilities"
license = "BSD-3-Clause OR GPL-2.0-only"
url = "https://www.acpica.org"
source = f"https://github.com/open-acpica/acpica/releases/download/{pkgver}/acpica-unix-{pkgver}.tar.gz"
sha256 = "4befda42e8b2bcce932b144727bf9f77228b49ca5329bf24d5f271966fb7bac2"
tool_flags = {"CFLAGS": ["-Wno-unknown-warning-option"]}
# no check target
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE.BSD-3-Clause")
