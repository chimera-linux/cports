pkgname = "python-jpype1"
pkgver = "1.8.1"
pkgrel = 1
build_style = "python_pep517"
make_env = {"JAVA_HOME": "/usr/lib/jvm/java-21-openjdk"}
hostmakedepends = [
    "apache-ant",
    "cmake",
    "ninja",
    "python-build",
    "python-installer",
    "python-scikit_build_core",
]
makedepends = [
    "openjdk21-jdk",
    "python-devel",
]
depends = [
    "python",
    "python-packaging",
]
pkgdesc = "Python to Java bridge"
license = "Apache-2.0"
url = "https://www.jpype.org"
source = f"$(PYPI_SITE)/j/jpype1/jpype1-{pkgver}.tar.gz"
sha256 = "d3b49ba73868eb16045d2870f23d50326caefad7782bb754a82a40738ca369ca"
# requires a running JVM and complex setup in container
options = ["!check"]
