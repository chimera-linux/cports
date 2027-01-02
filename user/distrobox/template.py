pkgname = "distrobox"
pkgver = "2.0.1"
pkgrel = 0
build_style = "go"
make_build_args = [
    f"-ldflags=-X github.com/89luca89/distrobox/pkg/version.Version={pkgver}",
    "./cmd/distrobox",
]
hostmakedepends = ["go"]
depends = ["curl", "podman", "polkit"]
pkgdesc = "Use any Linux distribution inside your terminal"
license = "GPL-3.0-only"
url = "https://distrobox.it"
source = f"https://github.com/89luca89/distrobox/archive/{pkgver}.tar.gz"
sha256 = "5ada51420b326985bc16f99a1f3c6bd887a03f20ba203d7cb12d9baca3b8dbff"
options = ["!lintcomp"]  # zsh _distrobox_running_containers
# Dash is required during the check phase
exec_wrappers = [("/usr/bin/sh", "dash")]


def install(self):
    self.install_bin("build/distrobox")
    self.install_bin("internal/inside-distrobox/assets/distrobox-init")
    self.install_bin("internal/inside-distrobox/assets/distrobox-export")
    self.install_bin("internal/inside-distrobox/assets/distrobox-host-exec")

    for subcommand in [
        "assemble",
        "create",
        "enter",
        "ephemeral",
        "generate-entry",
        "ls",
        "list",
        "rm",
        "stop",
        "upgrade",
    ]:
        self.install_link(f"usr/bin/distrobox-{subcommand}", "distrobox")

    self.install_man("man/man1/*.1", glob=True)
    self.install_file("docs/*.md", "usr/share/doc/distrobox", glob=True)

    self.install_file(self.files_path / "distrobox.conf", "usr/share/distrobox")

    self.install_file(
        "icons/terminal-distrobox-icon.svg",
        "usr/share/icons/hicolor/scalable/apps",
    )

    for size in [16, 22, 24, 32, 36, 48, 64, 72, 96, 128, 256]:
        self.install_file(
            f"icons/hicolor/{size}x{size}/apps/terminal-distrobox-icon.png",
            f"usr/share/icons/hicolor/{size}x{size}/apps",
        )

    self.install_completion("completions/bash/distrobox", "bash")
    self.install_completion("completions/zsh/_distrobox", "zsh")
