pattern = r"munt_([0-9_]+)"


def fetch_versions(self, src):
    return [v.replace("_", ".") for v in self.fetch_versions(src)]
