pkgname = "python-s3transfer"
pkgver = "0.19.4"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    # needs credentials
    "--deselect=tests/integration",
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python-botocore"]
checkdepends = ["python-pytest-xdist", *depends]
pkgdesc = "Amazon S3 transfer manager for python"
license = "Apache-2.0"
url = "https://github.com/boto/s3transfer"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "b81bf3087e5e06e289fdee21a9977a37aab55f5b40ff31d5739e1b00bed22460"


def init_check(self):
    self.make_check_args += [f"--numprocesses={self.make_jobs}"]
