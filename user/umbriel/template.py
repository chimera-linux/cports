pkgname = "umbriel"
pkgver = "1.0.0"
pkgrel = 0
build_style = "meson"
configure_args = [
    "-Dharness=disabled",
    "-Djemalloc=disabled",
    "-Dlcms2=enabled",
    "-Dlocaled=disabled",
    "-Dtests=disabled",
]
hostmakedepends = ["meson", "pkgconf", "wayland-progs"]
makedepends = [
    "cairo-devel",
    "dinit-dbus-dinit",
    "lcms2-devel",
    "libdisplay-info-devel",
    "libdrm-devel",
    "libei-devel",
    "libinput-devel",
    "libxcb-devel",
    "libxkbcommon-devel",
    "linux-headers",
    "mesa-devel",
    "mesa-gbm-devel",
    "nlohmann-json",
    "pango-devel",
    "pixman-devel",
    "tomlplusplus-devel",
    "udev-devel",
    "wayland-devel",
    "wayland-protocols",
    "wlroots0.20-devel",
    "xcb-util-wm-devel",
]
depends = [
    "dbus",
    "xdg-desktop-portal-umbriel",
    "xwayland-satellite",
]
pkgdesc = "Wayland compositor built on wlroots"
license = "MIT"
url = "https://github.com/noctalia-dev/umbriel"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "d10ef32170a990f06137e2b6854f7990cacb3416b5141367c66a8478fa274e05"
# tests are disabled at configure time
options = ["!check"]


def post_build(self):
    for shell in ["bash", "fish", "zsh"]:
        with open(self.cwd / f"umbriel.{shell}", "w") as f:
            self.do(f"{self.make_dir}/umbriel", "completions", shell, stdout=f)


def post_install(self):
    self.install_license("LICENSE")
    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"umbriel.{shell}", shell)
    self.rm(self.destdir / "usr/lib/systemd", recursive=True)
