pkgname = "sworkstyle"
pkgver = "1.4.0"
pkgrel = 0
build_style = "cargo"
hostmakedepends = ["cargo-auditable"]
makedepends = [
    "dinit-dbus",
    "rust-std",
    "turnstile",
]
pkgdesc = "Map workspace names to icons for sway"
license = "MIT"
url = "https://github.com/Lyr-7D1h/swayest_workstyle"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "1f5c9078b7967ed8dfb5a04941fcc218b7527f473ba60539bf6534f073fb0bd1"


def post_install(self):
    self.install_license("LICENSE")
    self.install_service(self.files_path / "sworkstyle.user")
