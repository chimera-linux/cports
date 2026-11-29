url = "https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc"
pattern = r"(\d+)\.[0-9a-f]{7}"


def fetch_versions(self, src):
    return [f"0_git{v}" for v in self.fetch_versions(src)]
