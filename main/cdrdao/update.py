url = "https://github.com/cdrdao/cdrdao/tags.atom"
pattern = r"tag/rel_([\d_]+)\""


def fetch_versions(self, src):
    return [v.replace("_", ".") for v in self.fetch_versions(src)]
