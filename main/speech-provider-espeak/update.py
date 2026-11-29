url = "https://github.com/project-spiel/speech-provider-espeak/tags"
pattern = r"SPEECH_PROVIDER_ESPEAK_([\d_]+)"


def fetch_versions(self, src):
    return [v.replace("_", ".") for v in self.fetch_versions(src)]
