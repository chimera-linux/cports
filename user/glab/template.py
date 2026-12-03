pkgname = "glab"
pkgver = "1.135.0"
pkgrel = 0
build_style = "go"
make_build_args = [
    "-ldflags",
    f"-X main.commit=v{pkgver} -X main.version={pkgver}",
    "gitlab.com/gitlab-org/cli/cmd/glab",
]
make_check_args = [
    "-skip",
    "TestIsTelemetryEnabled|TestLogin_DNF_TimerRefusesAConfigDirectoryAnotherUserOwns",
    "./...",
]
hostmakedepends = ["go"]
checkdepends = ["git"]
depends = ["git"]
pkgdesc = "Command-line frontend to interact with GitLab"
license = "MIT"
url = "https://gitlab.com/gitlab-org/cli"
source = f"{url}/-/releases/v{pkgver}/downloads/glab_{pkgver}_source.tar.gz"
sha256 = "7e39efe16991f3c318998f09de5ab9ba612ddd8634fbcf07dff75731b5236d97"
# check may be disabled
options = ["!cross"]

if self.profile.arch not in ["aarch64", "x86_64"]:
    # some tests are platform-specific
    options += ["!check"]


def post_prepare(self):
    self.do(
        "go",
        "run",
        "./cmd/gen-docs/docs.go",
        "--manpage",
        "--path",
        "./share/man/man1",
        allow_network=True,
    )


def post_build(self):
    for shell in ["bash", "fish", "zsh"]:
        with open(self.cwd / f"glab.{shell}", "w") as outf:
            self.do("build/glab", "completion", "--shell", shell, stdout=outf)


def pre_check(self):
    # glab test requires the source root to be a git directory
    self.do("git", "init", "-b", "master")


def post_install(self):
    self.install_license("LICENSE")
    self.install_man("share/man/man1/*", glob=True)
    for shell in ["bash", "fish", "zsh"]:
        self.install_completion(f"glab.{shell}", shell)
