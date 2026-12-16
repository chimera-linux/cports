pkgname = "stylua"
pkgver = "2.7.0"
pkgrel = 0
build_style = "cargo"
make_build_args = [
    "--features",
    "lua54,luajit,luau,fromstr,serialize",
]
make_install_args = [*make_build_args]
make_check_args = [*make_build_args]
hostmakedepends = ["cargo-auditable"]
makedepends = ["rust-std"]
pkgdesc = "Lua formatter"
license = "MPL-2.0"
url = "https://github.com/JohnnyMorganz/StyLua"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "27018cb66367994629a1c223af3ecaec43ca284e0c82bf27f8b8b4c92075e2f0"


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "stylua"))
