pkgname = "helm"
pkgver = "4.3.3"
pkgrel = 0
build_style = "go"
make_build_args = [
    f"-ldflags=-X helm.sh/helm/v4/internal/version.version=v{pkgver}",
    "./cmd/helm",
]
# disable tests needing network access, StatusWaitForDelete is flaky
make_check_args = [
    "-skip",
    "TestRenderWithDNS|TestRuntimeExtismV1InvokePlugin|TestPullRun_ChartNotFound|TestVCSInstaller|TestStatusWaitForDelete",
    "./...",
]
hostmakedepends = ["go"]
pkgdesc = "Package manager for Kubernetes"
license = "Apache-2.0"
url = "https://github.com/helm/helm"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "f955a81b2716ae85bd373e324893952b087bcd0cdaa08a39fde10161eb528189"
# generate completions with built binary
options = ["!cross"]


def post_build(self):
    for shell in ["bash", "fish", "zsh"]:
        with open(self.cwd / f"helm.{shell}", "w") as outf:
            self.do("build/helm", "completion", shell, stdout=outf)


def post_install(self):
    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"helm.{shell}", shell)
