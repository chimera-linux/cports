pkgname = "python-pyrate-limiter"
pkgver = "4.6.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatchling",
    "python-installer",
    "python-setuptools",
    "python-uv-dynamic-versioning",
]
depends = ["python-filelock"]
checkdepends = [
    "python-pytest",
    "python-pytest-asyncio",
    "python-pytest-xdist",
    *depends,
]
pkgdesc = "Rate-limiter using leaky-bucket algorithm"
license = "MIT"
url = "https://github.com/vutran1710/PyrateLimiter"
source = f"$(PYPI_SITE)/p/pyrate-limiter/pyrate_limiter-{pkgver}.tar.gz"
sha256 = "9530258e021193e776ff348a95106c88569e033fa43248e5fc484959ae9d4b40"
# tests need a bunch of stuff
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
