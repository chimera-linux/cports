pkgver = "-".join(self.pkgver.rsplit(".", 1)).removesuffix("-0")
url = "https://steamdeck-packages.steamos.cloud/archlinux-mirror/sources/holo-main"
pattern = r"holo-config-kernel-(\d+(?:[.-]\d+)*)"
