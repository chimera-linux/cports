pkgname = "rage"
pkgver = "0.13.0"
pkgrel = 0
build_style = "cargo"
make_build_args = [
    "--features",
    "mount",
]
# check needs the feature flag for rage-mount
make_check_args = [*make_build_args]
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = [
    "bzip2-devel",
    "fuse-devel",
    "rust-std",
    "zstd-devel",
]
pkgdesc = "Rust implementation of age"
license = "MIT OR Apache-2.0"
url = "https://github.com/str4d/rage"
source = f"{url}/archive/v{pkgver}.tar.gz"
sha256 = "de27faca0514d83d89ab42cd52657e263b0e0b4434accb621cf571df6a803ff8"


def init_build(self):
    self.make_build_env["RAGE_ASSETS_DIR"] = "assets"


def post_build(self):
    from cbuild.util import cargo

    for dir in ["manpages", "completions"]:
        self.mv(
            f"rage/assets/{dir}",
            f"{cargo.target_path(self, '')}/{dir}",
        )


def install(self):
    from cbuild.util import cargo

    for bin in ["", "-keygen", "-mount"]:
        self.install_bin(cargo.target_path(self, f"rage{bin}"))
        self.install_man(
            cargo.target_path(self, f"manpages/man1/rage{bin}.1.gz")
        )
        self.install_completion(
            cargo.target_path(self, f"completions/rage{bin}.bash"),
            "bash",
            f"rage{bin}",
        )
        self.install_completion(
            cargo.target_path(self, f"completions/_rage{bin}"),
            "zsh",
            f"rage{bin}",
        )
        self.install_completion(
            cargo.target_path(self, f"completions/rage{bin}.fish"),
            "fish",
            f"rage{bin}",
        )

    self.install_license("LICENSE-APACHE")
    self.install_license("LICENSE-MIT")
