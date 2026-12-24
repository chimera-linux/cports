pkgname = "holo-config-kernel"
pkgver = "1.0.1"
_holover = "3.10"
pkgrel = 0
_ver = "-".join(pkgver.rsplit(".", 1)).removesuffix("-0")
pkgdesc = "Configuration files from SteamOS"
license = "LGPL-2.0-or-later"
url = "https://steamdeck-packages.steamos.cloud/archlinux-mirror/sources"
source = f"{url}/holo-{_holover}/holo-config-kernel-{_ver}.src.tar.gz"
sha256 = "661a6417c04422787c07695ed6609afe241c5814061e9f5c56e7c6bea24fa573"


def install(self):
    self.install_file(
        self.files_path / "limits.conf",
        "usr/share/pam/security/limits.d",
        name="26-steam-limits.conf",
    )
    for f in self.find(".", "*.conf", files=True):
        pfx, name = f.name.split("_", 1)
        self.install_file(f, f"usr/lib/{pfx}", name=name)
