pattern = r"v(2.1-\d+)"


def fetch_versions(self, src):
    return [v.replace("-", "_p") for v in self.fetch_versions(src)]
