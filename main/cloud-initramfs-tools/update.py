url = "https://salsa.debian.org/cloud-team/cloud-initramfs-tools/-/tags"
pattern = r"debian/([0-9.]+.debian[0-9]+)<"


def fetch_versions(self, src):
    return [v.replace(".debian", "_p") for v in self.fetch_versions(src)]
