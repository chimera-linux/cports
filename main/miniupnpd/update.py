url = "https://github.com/miniupnp/miniupnp/tags"
pattern = r"miniupnpd_([\d\_]+).tar.gz"


def fetch_versions(self, src):
    return [v.replace("_", ".") for v in self.fetch_versions(src)]
