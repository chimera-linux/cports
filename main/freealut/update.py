url = "https://github.com/vancegroup/freealut/tags"
pattern = r"freealut_([\d\_]+).tar.gz"


def fetch_versions(self, src):
    return [v.replace("_", ".") for v in self.fetch_versions(src)]
