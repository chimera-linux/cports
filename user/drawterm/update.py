url = "https://git.9front.org/plan9front/drawterm/HEAD/log.html"
pattern = r"(\d\d\d\d/\d\d/\d\d)"  # YYYY/mm/dd


def fetch_versions(self, src):
    return [("0_git" + v.replace("/", "")) for v in self.fetch_versions(src)]
