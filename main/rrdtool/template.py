pkgname = "rrdtool"
pkgver = "1.11.0"
pkgrel = 0
build_style = "gnu_configure"
configure_args = ["--enable-python"]
make_dir = "."
hostmakedepends = [
    "automake",
    "bash",
    "gettext-devel",
    "libtool",
    "pkgconf",
    "python-pip",
    "python-setuptools",
]
makedepends = [
    "dinit-chimera",
    "glib-devel",
    "libxml2-devel",
    "pango-devel",
    "python-devel",
]
pkgdesc = "Round Robin Database Tool"
license = "GPL-2.0-or-later AND custom:FLOSS-License-Exception"
url = "https://oss.oetiker.ch/rrdtool"
source = f"https://github.com/oetiker/rrdtool-1.x/releases/download/v{pkgver}/rrdtool-{pkgver}.tar.gz"
sha256 = "24c345b5c077c1b2b2fcbc1a364f1da051650fb6743ad5213096adc04c862ed4"


def post_install(self):
    self.install_license("COPYRIGHT")
    self.install_service(self.files_path / "rrdcached")


@split("devel")
def _(self):
    return self.default_devel()


@split("python")
def _(self):
    self.subdesc = "Python bindings"
    self.depends += ["python"]

    return ["usr/lib/python*", "usr/share/rrdtool/examples/*.py"]
