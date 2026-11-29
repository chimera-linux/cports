def fetch_versions(self, src):
    return [v.replace(".beta", "_beta") for v in self.fetch_versions(src)]
