pkgname = "CUnit"
pattern = r"/CUnit-([0-9\-\.]+).tar.bz2"


def fetch_versions(self, src):
    return [v.replace("-", ".") for v in self.fetch_versions(src)]
