pattern = r"/pgn-extract-(\d\d-\d\d)"


def fetch_versions(self, src):
    return [v.replace("-", ".") for v in self.fetch_versions(src)]
