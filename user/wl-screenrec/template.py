pkgname = "wl-screenrec"
pkgver = "0.3.3"
pkgrel = 0
build_style = "cargo"
hostmakedepends = [
    "cargo-auditable",
    "pkgconf",
]
makedepends = [
    "ffmpeg-devel",
    "libdrm-devel",
    "rust-std",
    "vulkan-headers",
]
pkgdesc = "Screen recorder for wlroots"
license = "Apache-2.0"
url = "https://github.com/russelltg/wl-screenrec"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "d530b886c297d96a58128da91ec6c29771d38bc5ccff8087e631ca772d21a838"
hardening = ["vis", "cfi"]
# checks require a wayland compositor to be running
options = ["!check", "!cross"]


def post_build(self):
    from cbuild.util import cargo

    for shell in ["bash", "fish", "zsh"]:
        with open(self.cwd / f"wl-screenrec.{shell}", "w") as f:
            self.do(
                cargo.target_path(self, "wl-screenrec"),
                "--generate-completions",
                shell,
                stdout=f,
            )


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "wl-screenrec"))
    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"wl-screenrec.{shell}", shell, "wl-screenrec")
