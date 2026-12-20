pkgname = "python-jaraco.collections"
pkgver = "5.2.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
    "python-wheel",
]
depends = [
    "python-jaraco.text",
]
checkdepends = [
    "python-pytest",
    *depends,
]
pkgdesc = "Supplementary models and classes for collections"
license = "MIT"
url = "https://github.com/jaraco/jaraco.collections"
source = f"$(PYPI_SITE)/j/jaraco_collections/jaraco_collections-{pkgver}.tar.gz"
sha256 = "dab81970bad6f0ab53b20745f1b01da37926e4c0fcd425046aa45e0d8efa18ed"


def post_install(self):
    self.install_license("LICENSE")
