url = "https://github.com/project-spiel/libspiel/tags"
pattern = r"SPIEL_([\d_]+)"


def fetch_versions(self, src):
    return [v.replace("_", ".") for v in self.fetch_versions(src)]
