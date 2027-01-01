pkgname = "f2"
pkgver = "2.3.1"
pkgrel = 0
build_style = "go"
make_build_args = ["./cmd/f2"]
hostmakedepends = ["go"]
checkdepends = ["perl-image-exiftool-progs"]
pkgdesc = "Command-line tool for batch renaming files and directories"
license = "MIT"
url = "https://github.com/ayoisaiah/f2"
source = f"https://github.com/ayoisaiah/f2/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "72544c0377a5ed99dccc9e70e235b076815fe0796df8847076eac76b71a495e0"


def post_install(self):
    self.install_license("LICENCE")
    with self.pushd("scripts/completions"):
        for sh in ("bash", "fish", "zsh"):
            self.install_completion("f2." + sh, sh)
