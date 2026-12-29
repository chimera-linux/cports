pkgname = "ashell"
pkgver = "0.12.1"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable", "cmake", "pkgconf"]
makedepends = [
    "dbus-devel",
    "libpulse-devel",
    "libxkbcommon-devel",
    "pipewire-devel",
    "rust-std",
    "udev-devel",
    "wayland-devel",
]
pkgdesc = "Ready to go status bar for wayland compositors"
license = "GPL-3.0-or-later"
url = "https://github.com/MalpenZibo/ashell"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "092c09555c06711a03d9cc9324eacce08257e14862d8f2dc3a528041bec08b41"
# aws-lc-sys fails to compile with clang without cmake builder
env = {"AWS_LC_SYS_CMAKE_BUILDER": "1"}
