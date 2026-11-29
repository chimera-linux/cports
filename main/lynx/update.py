def fetch_versions(self, src):
    return [v.replace("dev.", "_pre") for v in self.fetch_versions(src)]
