pkgname = "niri"
pkgver = "26.04"
pkgrel = 1
build_style = "cargo"
make_build_args = [
    "--no-default-features",
    "--features",
    "dbus,dinit,xdp-gnome-screencast",
]
make_check_args = [*make_build_args]
make_check_env = {"XDG_RUNTIME_DIR": "/tmp", "RAYON_NUM_THREADS": "2"}
hostmakedepends = [
    "cargo-auditable",
    "pkgconf",
]
makedepends = [
    "cairo-devel",
    "dinit-dbus-dinit",
    "libdisplay-info-devel",
    "libinput-devel",
    "libseat-devel",
    "libxkbcommon-devel",
    "mesa-devel",
    "pango-devel",
    "pipewire-devel",
    "pixman-devel",
    "rust-std",
    "udev-devel",
]
depends = [
    "dinit-dbus",
    "so:libEGL.so.1!libglvnd",
    "xwayland-satellite",
]
checkdepends = ["dbus", "xkeyboard-config"]
pkgdesc = "Scrollable-tiling wayland compositor"
license = "GPL-3.0-or-later"
url = "https://github.com/niri-wm/niri"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "134c602d8e0d53413a52d6cd58f9ce7e79a07d03288ee0a51ba1abd5db1b1ad9"
# cross: generates completions using host binary
options = ["!cross"]

if self.profile.wordsize == 32:
    # rust libc time32 broken interaction with pipewire-rs
    # broken libspa_sys::timespec and pipewire_sys::timespec
    broken = "weird pipewire api stuff"


def post_patch(self):
    # .user suffix so install_service lands them in usr/lib/dinit.d/user
    self.cp("resources/dinit/niri", "resources/dinit/niri.user")
    self.cp("resources/dinit/niri.target", "resources/dinit/niri.target.user")


def post_build(self):
    from cbuild.util import cargo

    for shell in ["bash", "fish", "zsh"]:
        with open(self.cwd / f"niri.{shell}", "w") as f:
            self.do(
                cargo.target_path(self, "niri"),
                "completions",
                shell,
                stdout=f,
            )


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "niri"))
    self.install_file("resources/niri.desktop", "usr/share/wayland-sessions")
    self.install_file(
        "resources/niri-portals.conf", "usr/share/xdg-desktop-portal"
    )

    self.install_bin("resources/niri-session")
    self.install_service("resources/dinit/niri.user")
    self.install_service("resources/dinit/niri.target.user")

    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"niri.{shell}", shell, "niri")
