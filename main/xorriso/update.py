url = "https://ftp.gnu.org/gnu/xorriso"


def fetch_versions(self, src):
    return [v.replace(".pl0", ".") for v in self.fetch_versions(src)]
