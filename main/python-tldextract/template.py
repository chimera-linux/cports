pkgname = "python-tldextract"
pkgver = "5.4.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
]
depends = [
    "python-filelock",
    "python-idna",
    "python-requests-file",
]
checkdepends = [
    "python-pytest",
    "python-pytest-httpserver",
    "python-pytest-mock",
    "python-pyyaml",
    "python-responses",
    "python-syrupy",
    "python-twisted",
    "python-werkzeug",
    *depends,
]
pkgdesc = "Separates url's subdomain, domain, and public suffix"
license = "BSD-3-Clause"
url = "https://github.com/john-kurkowski/tldextract"
source = f"$(PYPI_SITE)/t/tldextract/tldextract-{pkgver}.tar.gz"
sha256 = "6c9223212c15c25c0da2bf7313893c14f175cb36b64a0c42da67a468e0c61ee3"


def post_install(self):
    self.install_license("LICENSE")
