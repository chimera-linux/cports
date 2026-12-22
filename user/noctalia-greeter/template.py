pkgname = "noctalia-greeter"
pkgver = "1.7.3"
pkgrel = 0
build_style = "meson"
hostmakedepends = [
    "meson",
    "pkgconf",
]
makedepends = [
    "cairo-devel",
    "fontconfig-devel",
    "freetype-devel",
    "harfbuzz-devel",
    "libjxl-devel",
    "librsvg-devel",
    "libwebp-devel",
    "libxkbcommon-devel",
    "libxml2-devel",
    "mesa-devel",
    "nlohmann-json",
    "pango-devel",
    "stb",
    "tomlplusplus-devel",
    "wayland-devel",
    "wayland-protocols",
    "wlroots0.20-devel",
]
depends = ["greetd"]
pkgdesc = "Greetd greeter"
license = "MIT"
url = "https://github.com/noctalia-dev/noctalia-greeter"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "c62bb5879e9db264d3bc1a9e4b9224e49f2c14da53be44204a0dd2b119c0082a"


def post_install(self):
    self.install_license("LICENSE")
    self.install_file(
        "examples/*", "usr/share/examples/noctalia-greeter", glob=True
    )
