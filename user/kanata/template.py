pkgname = "kanata"
pkgver = "1.13.0"
pkgrel = 0
build_style = "cargo"
# these tests open /dev/uinput, which is unavailable in the build chroot
make_check_args = ["--", "--skip", "tcp_layer_change_tests"]
hostmakedepends = ["cargo-auditable", "pkgconf"]
makedepends = ["rust-std", "udev-devel"]
pkgdesc = "Software keyboard remapper"
license = "LGPL-3.0-only"
url = "https://github.com/jtroo/kanata"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "d5545d186acdf640bb28fded0f178f42897bdd86ee050ce9c0794cec8a8367be"

if self.profile.wordsize == 32:
    broken = "needs atomic64"

if self.profile.arch in ["loongarch64"]:
    broken = "outdated nix crate, can't update"
