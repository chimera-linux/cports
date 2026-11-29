pattern = r"libunibreak_([\d\_]+)\""


def fetch_versions(self, src):
    return [v.replace("_", ".") for v in self.fetch_versions(src)]
