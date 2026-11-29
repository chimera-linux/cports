def fetch_versions(self, src):
    return [v.replace("alpha", "_alpha") for v in self.fetch_versions(src)]
