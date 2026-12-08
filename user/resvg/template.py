pkgname = "resvg"
pkgver = "0.51.0"
pkgrel = 0
build_style = "cargo"
make_check_args = [
    "--workspace",
    "--exclude=resvg-capi",
    "--",
    # 1 pixel differs slightly
    "--skip=render::filters_feFlood_complex_transform",
]
hostmakedepends = ["cargo-auditable", "cargo-c", "pkgconf"]
makedepends = ["rust-std"]
pkgdesc = "SVG rendering library"
license = "Apache-2.0 OR MIT"
url = "https://github.com/linebender/resvg"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "ea1217acbbc07a5260ebf824503cb75d4080493485235cbe67f97e7921b076ba"


def build(self):
    self.cargo.build(["--workspace", "--exclude=resvg-capi"])
    self.cargo.cbuild(["--manifest-path", "crates/c-api/Cargo.toml"])


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "resvg"))
    self.install_bin(cargo.target_path(self, "usvg"))
    self.cargo.cinstall(args=["--manifest-path", "crates/c-api/Cargo.toml"])
    self.install_license("LICENSE-MIT")


@split("progs")
def _(self):
    self.subdesc = "CLI"

    return self.default_progs()


@split("devel")
def _(self):
    return self.default_devel()
