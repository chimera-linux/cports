pkgname = "python-u-msgpack"
pkgver = "2.9.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python"]
checkdepends = ["python-pytest"]
pkgdesc = "Python msgpack serializer and deserializer"
license = "MIT"
url = "https://github.com/vsergeev/u-msgpack-python"
source = f"$(PYPI_SITE)/u/u-msgpack-python/u_msgpack_python-{pkgver}.tar.gz"
sha256 = "3f632940c2db108d71210795463e249b47e89a08eec0d54a5cdc1a202505ede9"


def post_install(self):
    self.install_license("LICENSE")
