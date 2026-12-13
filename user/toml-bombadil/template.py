pkgname = "toml-bombadil"
pkgver = "4.2.0"
pkgrel = 1
build_style = "cargo"
make_check_args = [
    "--",
    # bwrap issues
    "--skip=git::test::should_clone_repository",
    # needs network
    "--skip=gpg::test::should_encrypt",
    # ???
    "--skip=gpg::test::should_decrypt",
    "--skip=gpg::test::should_push_to_var",
    "--skip=gpg::test::should_not_encrypt_unkown_gpg_user",
]
hostmakedepends = ["cargo", "gnupg", "pkgconf"]
makedepends = ["libgit2-devel", "openssl4-devel"]
depends = ["gnupg"]
pkgdesc = "Dotfile manager program"
license = "MIT"
url = "https://oknozor.github.io/toml-bombadil"
source = f"https://github.com/oknozor/toml-bombadil/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "b911678642a1229908dfeabbdd7f799354346c0e37f3ac999277655e01b6f229"


def pre_prepare(self):
    # openssl 4
    self.do(
        "cargo",
        "update",
        "--package",
        "openssl-sys",
        "--precise",
        "0.9.118",
        allow_network=True,
    )


def post_install(self):
    self.install_license("LICENSE")
