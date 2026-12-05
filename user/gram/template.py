pkgname = "gram"
pkgver = "3.7.0"
pkgrel = 0
build_style = "cargo"
make_install_args = ["--locked"]
# Test disabled in official Gentoo packaging, seems to be problematic.
make_check_args = [
    "--",
    "--skip=gram::tests::test_window_edit_state_restoring_enabled",
]
hostmakedepends = [
    "cargo",
    "cmake",
    "curl",
    "elfutils",
    "gettext",
    "git",
    "gmake",
    "jq",
    "musl-progs",
    "pkgconf",
]
makedepends = [
    "fontconfig-devel",
    "libxcb-devel",
    "libxkbcommon-devel",
    "musl-devel",
    "openssl3-devel",
    "sqlite-devel",
    "vulkan-loader-devel",
    "wayland-devel",
    "zstd-devel",
]
pkgdesc = "Code editor for humanoid apes and grumpy toads"
license = "GPL-3.0-only"
url = "https://gram-editor.com"
source = f"https://codeberg.org/GramEditor/gram/archive/{pkgver}.tar.gz"
sha256 = "918337c7c776b8771bc4f69cd27c63eb5e33cfb87e62f6ed6de091a6fb350ca5"


def install(self):
    self.cargo.install(wrksrc="crates/gram")

    # Install support files.
    # Modified from the one supplied by the official Gentoo gram-bin package.
    self.install_file(
        self.files_path / "gram.desktop", "usr/share/applications"
    )

    self.install_file(
        "crates/gram/resources/app.liten.Gram.svg",
        "usr/share/icons/hicolor/scalable/apps",
    )
    self.install_file(
        "crates/gram/resources/app.liten.Gram.svg",
        "usr/share/icons/hicolor/symbolic/apps/",
    )
