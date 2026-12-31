pkgname = "niri"
pkgver = "26.12"
pkgrel = 0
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
    "glib-devel",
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
depends = ["xwayland-satellite"]
checkdepends = ["xkeyboard-config"]
dynamic_shlibs = ["libEGL.so.1"]
pkgdesc = "Scrollable-tiling wayland compositor"
license = "GPL-3.0-or-later"
url = "https://github.com/niri-wm/niri"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "5f569b775f50b1962c910d24009886977ee53cfd71b484a9cf43fe7ae59e1faf"
# cross: generates completions using host binary
options = ["!cross"]

if self.profile.wordsize == 32:
    # rust libc time32 broken interaction with pipewire-rs
    # broken libspa_sys::timespec and pipewire_sys::timespec
    broken = "weird pipewire api stuff"

# TODO: dinit graphical user session service, --notify-fd, etc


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
    # NOTE: remember we can't use `niri-session` or niri's dinit scripts here; see https://github.com/chimera-linux/cports/pull/5494
    self.install_file(
        "resources/niri.png", "usr/share/icons/hicolor/256x256/apps"
    )
    self.install_file(
        "resources/niri.svg", "usr/share/icons/hicolor/scalable/apps"
    )
    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"niri.{shell}", shell, "niri")
