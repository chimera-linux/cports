pkgname = "zathura"
pkgver = "2026.12.22"
pkgrel = 0
build_style = "meson"
hostmakedepends = [
    "appstream-glib",
    "gettext",
    "librsvg-progs",
    "meson",
    "pkgconf",
    "python-sphinx",
]
makedepends = [
    "file-devel",
    "girara-devel",
    "glib-devel",
    "gtk4-devel",
    "json-glib-devel",
    "libseccomp-devel",
    "sqlite-devel",
    "xxhash-devel",
]
checkdepends = [
    "check-devel",
    "desktop-file-utils",
    "xserver-xorg-xvfb",
]
pkgdesc = "Document viewer"
license = "Zlib"
url = "https://pwmt.org/projects/zathura"
source = f"{url}/download/zathura-{pkgver}.tar.xz"
sha256 = "9bf287fb0ebd79f6dd1cd370612f6ab12a429acae1c351044547aeec781ba705"


def post_install(self):
    self.install_license("LICENSE")


@split("devel")
def _(self):
    return self.default_devel()


@split("backends")
def _(self):
    self.subdesc = "backends"
    self.install_if = [self.parent]
    self.depends = [
        "virtual:zathura-pdf-poppler!zathura",
        "virtual:zathura-cb!zathura",
        "virtual:zathura-djvu!zathura",
        "virtual:zathura-ps!zathura",
    ]
    self.options = ["empty"]

    return []
