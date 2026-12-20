pkgname = "python-pyfuse3"
pkgver = "3.5.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "pkgconf",
    "python-build",
    "python-cython",
    "python-installer",
    "python-setuptools_scm",
    "python-wheel",
]
makedepends = ["fuse-devel", "python-devel", "linux-headers"]
depends = ["python-trio"]
checkdepends = ["python-pytest", *depends]
pkgdesc = "Python bindings for libfuse"
license = "LGPL-2.0-or-later"
url = "https://github.com/libfuse/pyfuse3"
source = f"{url}/releases/download/v{pkgver}/pyfuse3-{pkgver}.tar.gz"
sha256 = "88399a9494b88603230bba300f4ba9ad63fece5ed514ca3633d555a0c6a42b24"
