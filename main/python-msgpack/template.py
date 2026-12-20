pkgname = "python-msgpack"
pkgver = "1.2.4"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-cython",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
makedepends = ["python-devel"]
checkdepends = ["python-pytest"]
depends = ["python"]
pkgdesc = "MessagePack serializer for Python"
license = "Apache-2.0"
url = "https://msgpack.org"
source = f"https://github.com/msgpack/msgpack-python/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "4624fc187bac8ecca2cb6234bcda64dde7183c190087c3b9d0ab108718dfb043"


def pre_build(self):
    # upstream seems to require manual cythonization
    # https://github.com/msgpack/msgpack-python/commit/0b1c47b06b55d91c00c9f7153c4a9440ea878886
    self.do("cython", "msgpack/_cmsgpack.pyx")
