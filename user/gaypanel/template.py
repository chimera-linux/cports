pkgname = "gaypanel"
pkgver = "1.0.0"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["blueprint-compiler", "cargo-auditable", "pkgconf"]
makedepends = [
    "alsa-lib-devel",
    "dbus-devel",
    "gtk4-devel",
    "gtk4-layer-shell-devel",
    "libadwaita-devel",
    "libxkbcommon-devel",
    "openssl3-devel",
]
depends = ["blueprint-compiler", "bluez", "networkmanager"]
pkgdesc = "Panel for Wayland compositors"
license = "GPL-3.0-only"
url = "https://codeberg.org/pastthepixels/gaypanel"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "5a9f9d2279b917217c8b098b85c2c0c4487feb799e4e296e27300ae5981e444f"
