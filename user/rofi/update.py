pattern = r"([\d.]+\+wayland\d+)"


def fetch_versions(self, src):
    return [v.replace("+wayland", "_p") for v in self.fetch_versions(src)]
