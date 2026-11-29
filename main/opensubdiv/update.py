url = "https://github.com/PixarAnimationStudios/OpenSubdiv/tags"
pattern = r"v([\d\_]+).tar.gz"


def fetch_versions(self, src):
    return [v.replace("_", ".") for v in self.fetch_versions(src)]
