url = "https://codeberg.org/IPMITool/ipmitool/tags"
pattern = r"IPMITOOL_([\d\_]+).tar.gz"


def fetch_versions(self, src):
    return [v.replace("_", ".") for v in self.fetch_versions(src)]
