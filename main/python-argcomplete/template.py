pkgname = "python-argcomplete"
pkgver = "3.9.3"
pkgrel = 1
build_style = "python_pep517"
make_build_env = {"SETUPTOOLS_SCM_PRETEND_VERSION": pkgver}
hostmakedepends = [
    "python-build",
    "python-hatch_vcs",
    "python-hatchling",
    "python-installer",
]
depends = ["python"]
checkdepends = [
    "bash",
    "python-pexpect",
    "zsh",
]
pkgdesc = "Python tab completion plugin"
license = "Apache-2.0"
url = "https://github.com/kislyuk/argcomplete"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "20d0117eb3b04a12ef1aedd9825eed01e841e14ff8b6967cea4b2088953a718e"


# this is identical to the default check, but without pytest
def check(self):
    whl = [str(p.relative_to(self.cwd)) for p in self.cwd.glob("dist/*.whl")]

    self.rm(".cbuild-checkenv", recursive=True, force=True)
    self.do(
        "python3",
        "-m",
        "venv",
        "--without-pip",
        "--system-site-packages",
        "--clear",
        ".cbuild-checkenv",
    )

    envpy = self.chroot_cwd / ".cbuild-checkenv/bin/python3"

    self.do(envpy, "-m", "installer", *whl)
    self.do(envpy, "test/test.py", path=[envpy.parent])
