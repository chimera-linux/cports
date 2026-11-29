url = "https://github.com/9fans/plan9port/commits/master.atom"
pattern = r"<updated>(\d\d\d\d-\d\d-\d\d)T"  # YYYY-mm-dd


def fetch_versions(self, src):
    return [("0_git" + v.replace("-", "")) for v in self.fetch_versions(src)]
