pkgname = "python-multidict"
pkgver = "7.3.0"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    # no codspeed
    "--ignore=tests/test_multidict_benchmarks.py",
    "--ignore=tests/test_views_benchmarks.py",
    "--ignore=tests/test_watched_benchmarks.py",
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
makedepends = ["python-devel"]
checkdepends = [
    "python-hypothesis",
    "python-objgraph",
    "python-psutil",
    "python-pytest",
]
depends = ["python"]
pkgdesc = "Multidict implementation from aiohttp"
license = "Apache-2.0"
url = "https://github.com/aio-libs/multidict"
source = f"$(PYPI_SITE)/m/multidict/multidict-{pkgver}.tar.gz"
sha256 = "585b872616cf8b13fb406ade703174f8adc7787e947e2819ce7558cb6e56ae1c"
# can't find its native .so
options = ["!check"]
