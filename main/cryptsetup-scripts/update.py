pattern = r"cryptsetup\ Debian\ release\ 2:([\d\w.\-~+]+)"
ignore = ["*rc*", "*~*", "*exp*"]


def fetch_versions(self, src):
    return [v.replace("-", ".") for v in self.fetch_versions(src)]
