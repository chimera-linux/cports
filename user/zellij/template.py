pkgname = "zellij"
pkgver = "0.46.1"
pkgrel = 0
build_style = "cargo"
# check fails because of wasm target
# https://github.com/zellij-org/zellij/blob/c25166c30af05a39f189c7520e3ab0e6a50905be/zellij-utils/src/consts.rs#L96
make_build_args = [
    "--no-default-features",
    "--features=plugins_from_target,terminal,web_server_capability",
]
make_install_args = [*make_build_args]
make_check_args = [*make_build_args, "--release"]
hostmakedepends = ["cargo-auditable", "cmake", "pkgconf", "rust-bindgen"]
makedepends = ["curl-devel", "rust-std", "sqlite-devel", "zstd-devel"]
pkgdesc = "Terminal workspace with batteries included"
license = "MIT"
url = "https://zellij.dev"
source = (
    f"https://github.com/zellij-org/zellij/archive/refs/tags/v{pkgver}.tar.gz"
)
sha256 = "f512621f3f54970ba46fc736e0f6581a438db9da1e5c3a8b69b314296f938a80"
# generates completions with host bin
options = ["!cross"]


def post_build(self):
    from cbuild.util import cargo

    for shell in ["bash", "fish", "zsh"]:
        with open(self.cwd / f"assets/zellij.{shell}", "w") as o:
            self.do(
                cargo.target_path(self, "zellij"),
                "setup",
                "--generate-completion",
                shell,
                stdout=o,
            )


def post_install(self):
    self.install_license("LICENSE.md")

    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"assets/zellij.{shell}", shell)

    self.install_file(
        "assets/dev.zellij.Zellij.desktop", "usr/share/applications"
    )
    self.install_file(
        "assets/dev.zellij.Zellij.metainfo.xml", "usr/share/metainfo"
    )
    self.install_file(
        "assets/logo.svg",
        "usr/share/icons/hicolor/scalable/apps",
        name="dev.zellij.Zellij.svg",
    )

    for size in [128, 256, 512]:
        self.install_file(
            f"zellij-utils/assets/icons/logo{size}.png",
            f"usr/share/icons/hicolor/{size}x{size}/apps",
            name="dev.zellij.Zellij.png",
        )
