pkgname = "nihtest"
pkgver = "1.12.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python-dateutil"]
checkdepends = ["cmake", "ninja", *depends]
pkgdesc = "Testing tool for command line utilities"
license = "BSD-3-Clause"
url = "https://github.com/nih-at/nihtest"
source = f"{url}/releases/download/v{pkgver}/nihtest-{pkgver}.tar.gz"
sha256 = "d48f67ca64939a673a7911450047f216f0f1b9fe221238b3d484d6cdf105fbf7"


def check(self):
    from cbuild.util import cmake

    for func in [cmake.configure, cmake.build, cmake.ctest]:
        func(pkg=self, build_dir="build")


def post_install(self):
    self.install_license("LICENSE")
    self.install_man("manpages/nihtest-case.man", name="nihtest-case", cat=5)
    self.install_man("manpages/nihtest.conf.man", name="nihtest.conf", cat=5)
    self.install_man("manpages/nihtest.man", name="nihtest", cat=1)
