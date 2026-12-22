pkgname = "cronie"
pkgver = "1.8.0"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--enable-anacron",
    "--with-inotify",
    "--with-pam",
    "--without-selinux",
]
hostmakedepends = ["automake", "libtool"]
makedepends = ["dinit-chimera", "linux-pam-devel", "musl-obstack-devel"]
depends = ["cmd:run-parts!debianutils"]
pkgdesc = "Cron daemon"
license = "ISC AND BSD-2-Clause AND BSD-3-Clause AND GPL-2.0-or-later"
url = "https://github.com/cronie-crond/cronie"
source = f"{url}/releases/download/cronie-{pkgver}/cronie-{pkgver}.tar.gz"
sha256 = "5092c8604390df268965495198a809e7c76577156d747355cfe3ee2c6535d70b"
tool_flags = {"LDFLAGS": ["-lobstack"]}
file_modes = {"usr/bin/crontab": ("root", "root", 0o4755)}
hardening = ["vis", "cfi"]
options = ["etcfiles"]


def post_install(self):
    self.install_license("COPYING")

    self.install_service(self.files_path / "crond")
    self.install_tmpfiles(self.files_path / "tmpfiles.conf")

    self.install_file("contrib/anacrontab", "etc")
    self.install_file(self.files_path / "crontab", "etc")

    self.install_file("contrib/0anacron", "etc/cron.hourly", mode=0o755)
    self.install_file("contrib/0hourly", "etc/cron.d")

    self.install_file(self.files_path / "cron.deny", "etc")
    self.install_file(
        self.files_path / "anacron.default", "etc/default", name="anacron"
    )

    # new-style pam.d paths
    self.rename("etc/pam.d", "usr/lib/pam.d", relative=False)
