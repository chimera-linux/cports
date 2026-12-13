pkgname = "waybar"
pkgver = "0.16.0"
pkgrel = 0
build_style = "meson"
configure_args = [
    "-Dcava=disabled",
    "-Ddbusmenu-gtk=enabled",
    "-Djack=disabled",
    "-Dlibevdev=enabled",
    "-Dlibinput=enabled",
    "-Dlibnl=enabled",
    "-Dlibudev=enabled",
    "-Dlogind=enabled",
    "-Dman-pages=enabled",
    "-Dmpd=enabled",
    "-Dmpris=enabled",
    "-Dpipewire=enabled",
    "-Dpulseaudio=enabled",
    "-Drfkill=enabled",
    "-Dsndio=disabled",
    "-Dsystemd=disabled",
    "-Dtests=enabled",
    "-Dupower_glib=enabled",
    "-Dwireplumber=enabled",
]
hostmakedepends = [
    "gobject-introspection",
    "libxml2-progs",
    "meson",
    "pkgconf",
    "scdoc",
    "wayland-protocols",
]
makedepends = [
    "catch2-devel",
    "date-devel",
    "dinit-chimera",
    "dinit-dbus",
    "fmt-devel",
    "gobject-introspection-devel",
    "gtk-layer-shell-devel",
    "gtkmm3.0-devel",
    "jsoncpp-devel",
    "libdbusmenu-devel",
    "libevdev-devel",
    "libinput-devel",
    "libmpdclient-devel",
    "libnl-devel",
    "libpulse-devel",
    "libsigc++2-devel",
    "libxkbcommon-devel",
    "modemmanager-devel",
    "pipewire-devel",
    "playerctl-devel",
    "spdlog-devel",
    "turnstile",
    "udev-devel",
    "upower-devel",
    "wayland-devel",
    "wireplumber-devel",
]
pkgdesc = "Wayland bar for Sway and wlroots-based compositors"
license = "MIT"
url = "https://github.com/Alexays/Waybar"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "ce74962053002c35e80f569298baebd6887088c80454d0ce9a2c9ca5e21e97c7"
options = ["etcfiles", "!cross"]


def post_install(self):
    self.install_license("LICENSE")
    self.install_service(self.files_path / "waybar.user")
