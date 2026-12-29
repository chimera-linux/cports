pkgname = "android-udev-rules"
pkgver = "20261223"
pkgrel = 0
pkgdesc = "Comprehensive Android udev rules collection"
license = "GPL-3.0-or-later"
url = "https://github.com/M0Rf30/android-udev-rules"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "53ab824907345df52c0aef0a6d96e383035db8c321158dff94bca8545a50451a"
options = ["!splitudev"]


def install(self):
    self.install_sysusers(self.files_path / "adbusers.conf", name="adbusers")
    self.install_file("51-android.rules", "usr/lib/udev/rules.d")
