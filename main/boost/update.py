url = "https://www.boost.org/users/download"
pattern = r">boost_([\d_]+).tar.bz2<"


def fetch_versions(self, src):
    return [v.replace("_", ".") for v in self.fetch_versions(src)]
