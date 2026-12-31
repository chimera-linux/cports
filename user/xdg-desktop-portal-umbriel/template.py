pkgname = "xdg-desktop-portal-umbriel"
pkgver = "1.0.0"
pkgrel = 0
build_style = "meson"
configure_args = ["-Dpicker=true", "-Dtests=false"]
hostmakedepends = ["glib-devel", "meson", "pkgconf", "wayland-progs"]
makedepends = [
    "cairo-devel",
    "fontconfig-devel",
    "freetype-devel",
    "glib-devel",
    "harfbuzz-devel",
    "libdrm-devel",
    "libxkbcommon-devel",
    "mesa-devel",
    "mesa-gbm-devel",
    "nlohmann-json",
    "pango-devel",
    "pipewire-devel",
    "sdbus-cpp-devel",
    "stb",
    "tomlplusplus-devel",
    "wayland-devel",
    "wayland-protocols",
]
depends = ["xdg-desktop-portal"]
pkgdesc = "Umbriel implementation of xdg-desktop-portal"
license = "MIT"
url = "https://github.com/noctalia-dev/xdg-desktop-portal-umbriel"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "c0ed592a943da0d97f7f018dccb167138bcfcc277a28fac5f499cb48721c8877"
# tests are disabled at configure time
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
    self.rm(self.destdir / "usr/lib/systemd", recursive=True)
