pattern = r"refs/tags/V(\d-\d-\d)"


def fetch_versions(self, src):
    return [v.replace("-", ".") for v in self.fetch_versions(src)]
