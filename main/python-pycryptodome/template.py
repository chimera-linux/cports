pkgname = "python-pycryptodome"
pkgver = "4.8.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
]
makedepends = ["python-devel"]
depends = [
    # ctypes loaded
    "gmp",
    "python",
]
checkdepends = ["python-pytest"]
renames = ["python-pycryptodomex"]
pkgdesc = "Self-contained cryptographic library for Python"
subdesc = "PyCrypto compatibility layer"
license = "BSD-2-Clause AND Unlicense"
url = "https://www.pycryptodome.org"
# tests not on pypi
source = f"https://github.com/Legrandin/pycryptodome/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "40bf26ceb4009dd98ffa64b49d78799010b108714b7187adde2bac5c0fce4d51"


# this is identical to the default check, we just have to call a different entrypoint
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
    self.do(
        envpy,
        "-m",
        "Crypto.SelfTest",
        path=[envpy.parent],
    )


def post_install(self):
    self.install_license("LICENSE.rst")
