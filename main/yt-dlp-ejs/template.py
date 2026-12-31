pkgname = "yt-dlp-ejs"
# the version must match the version specified in yt-dlp's pyproject.toml
# https://github.com/yt-dlp/yt-dlp/wiki/EJS#option-1-install-the-yt-dlp-ejs-python-package
pkgver = "0.9.0"
pkgrel = 0
build_style = "python_pep517"
make_build_env = {"EJS_BUILD_SKIP_INSTALL": "1"}
hostmakedepends = [
    "esbuild",
    "nodejs",
    "python-build",
    "python-hatch_vcs",
    "python-hatchling",
    "python-installer",
]
checkdepends = ["python-pytest"]
pkgdesc = "External JavaScript for yt-dlp"
license = "Unlicense"
url = "https://github.com/yt-dlp/ejs"
source = f"$(PYPI_SITE)/y/yt_dlp_ejs/yt_dlp_ejs-{pkgver}.tar.gz"
sha256 = "2a2c83c142f2db31bb088bbd40eb29ea3cd4740d501d7d4d895a7d29f3582561"


def prepare(self):
    self.do("npm", "ci", allow_network=True)
    self.do(
        "node",
        "--experimental-strip-types",
        "src/yt/solver/test/download.ts",
        allow_network=True,
    )


def check(self):
    from cbuild.util import python

    # the test_modules.py assumes that core.min.js and lib.min.js will be
    # present in chroot_cwd so rather than patching the test_modules.py file,
    # move it to the default dest in pybin
    envpy = python.setup_wheel_venv(self, ".cbuild-checkenv")
    self.cp(
        "test/test_modules.py",
        f".cbuild-checkenv/lib/python{self.python_version}/site-packages/yt_dlp_ejs",
    )
    self.do(
        envpy,
        "-m",
        "pytest",
        wrksrc=f".cbuild-checkenv/lib/python{self.python_version}/site-packages/yt_dlp_ejs",
    )

    self.do("node", "--test")


def post_install(self):
    self.install_license("LICENSE")


@split("nodejs")
def _(self):
    self.subdesc = "nodejs runtime"
    self.install_if = [self.parent]
    self.depends = ["nodejs"]
    self.options = ["empty"]
    return []
