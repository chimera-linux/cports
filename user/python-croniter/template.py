pkgname = "python-croniter"
pkgver = "8.0.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-hatchling",
    "python-installer",
]
depends = ["python-dateutil", "python-pytz"]
checkdepends = ["python-dateutil", "python-pytest", "python-pytz"]
pkgdesc = "Iteration support for datetime objects with cron like format"
license = "MIT"
url = "https://github.com/pallets-eco/croniter"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "a0398a36b837420a038c82c39d595ff301f8ebfa514979db3d5a77c7f3201f7d"


def post_install(self):
    self.install_license("LICENSE")
