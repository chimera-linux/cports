pattern = r"refs/tags/([\d.-]+)"
ignore = ["1*", ".", "[6789][0-9]"]


def fetch_versions(self, src):
    return [v.replace("-", ".") for v in self.fetch_versions(src)]
