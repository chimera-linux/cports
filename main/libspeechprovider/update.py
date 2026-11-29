url = "https://github.com/project-spiel/libspeechprovider/tags"
pattern = r"SPEECHPROVIDER_([\d_]+)"


def fetch_versions(self, src):
    return [v.replace("_", ".") for v in self.fetch_versions(src)]
