pkgname = "python-sqlalchemy"
pkgver = "2.1.10"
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
checkdepends = ["python-pytest", "sqlite"]
pkgdesc = "Database abstraction library"
license = "MIT"
url = "https://www.sqlalchemy.org"
source = f"$(PYPI_SITE)/S/SQLAlchemy/sqlalchemy-{pkgver}.tar.gz"
sha256 = "fea5643722303be9cd9a9bb18924fb451046522d3a83d9b1dea118411575b182"
# too long with broken selection of backends on some
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
