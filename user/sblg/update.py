url = "https://api.github.com/repos/kristapsdz/sblg/git/refs/tags"
pattern = r"refs/tags/VERSION_([\d\_]+)\""


def fetch_versions(self, src):
    return [v.replace("_", ".") for v in self.fetch_versions(src)]
