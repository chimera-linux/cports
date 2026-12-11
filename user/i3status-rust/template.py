pkgname = "i3status-rust"
pkgver = "0.40.1"
pkgrel = 0
build_style = "cargo"
make_build_args = [
    "--no-default-features",
    "--features=icu_calendar,maildir,notmuch,pipewire,pulseaudio",
]
make_install_args = [*make_build_args]
make_check_args = [*make_build_args]
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = [
    "curl-devel",
    "dbus-devel",
    "libpulse-devel",
    "lm-sensors-devel",
    "notmuch-devel",
    "openssl4-devel",
    "pango-devel",
    "pipewire-devel",
    "rust-std",
]
pkgdesc = "Generates content on bars that support the i3bar protocol"
license = "GPL-3.0-only"
url = "https://github.com/greshake/i3status-rust"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "02282374ca07561c97be9a7d22bb8e7809cef598c23ae0b0bb0dabbf043c3aa0"
# font loading issues in sandbox
options = ["!check"]

if self.profile.wordsize == 32:
    broken = "needs atomic64"


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "i3status-rs"))
    self.install_files("files", "usr/share", name="i3status-rust")
