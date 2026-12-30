# the vimrc is shared with vim-classic, rebuild that too if you change it
pkgname = "vim"
pkgver = "9.2.1245"
pkgrel = 1
build_style = "gnu_configure"
configure_args = [
    "--enable-acl",
    "--enable-gui=no",
    "--enable-luainterp=yes",
    # dynamically loaded so the language runtimes don't need to be installed
    "--enable-rubyinterp=dynamic",
    "--enable-python3interp=dynamic",
    "--with-compiledby=Chimera Linux",
    "--without-x",
]
configure_gen = ["autoreconf", "-if", "src"]
make_dir = "."
# install targets race each other for directories
make_install_args = ["-j1"]
make_check_target = "test"
hostmakedepends = ["automake", "pkgconf"]
makedepends = [
    "acl-devel",
    "libsodium-devel",
    "lua5.4-devel",
    "ncurses-devel",
    "python-devel",
    "ruby-devel",
]
# depend on python recommends so it gets included in staging rebuilds
depends = [
    "virtual:python-python3.15-meta!python",
    self.with_pkgver("vim-xxd"),
]
pkgdesc = "Vi-style text editor"
license = "Vim"
url = "https://www.vim.org"
source = f"https://github.com/vim/vim/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "4238a92338251c1ef9da0a2e0d3ebfa21e723038687d75878e964d64ff51e13d"
tool_flags = {
    "CFLAGS": [
        '-DSYS_VIMRC_FILE="/usr/share/vim/vimrc"',
    ]
}
# require a million system-specific fixes
options = ["!check"]


def post_install(self):
    self.install_file(self.files_path / "vimrc", "usr/share/vim")
    self.install_license("LICENSE")
    # gui is not built, refers to nothing
    self.uninstall("usr/share/applications/gvim.desktop")
    # chimerautils-extra ex/view conflict with these symlinks
    self.uninstall("cmd:ex")
    self.uninstall("cmd:view")


@split("xxd")
def _(self):
    self.pkgdesc = "Tool for viewing/editing hex dumps"
    self.provides = [self.with_pkgver("xxd")]
    return [
        "usr/bin/xxd",
        "usr/share/man/man1/xxd.1",
        "usr/share/man/*/man1/xxd.1",
    ]
