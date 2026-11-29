url = "https://github.com/rust-lang/rust-analyzer"
pattern_style = "git_forge"
pattern = r"refs/tags/(\d+\-\d+\-\d+)"
ignore = ["nightly"]


def fetch_versions(self, src):
    return [v.replace("-", ".") for v in self.fetch_versions(src)]
