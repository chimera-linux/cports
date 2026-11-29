pattern = r"tag/v([\d._p]+)\""


def fetch_versions(self, src):
    return [v.replace(".p", "_p") for v in self.fetch_versions(src)]
