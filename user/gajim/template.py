pkgname = "gajim"
pkgver = "2.8.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "gettext-devel",
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = [
    "cairo",
    "geoclue",
    "glib",
    "glycin-gtk4",
    "gsound",
    "gspell",
    "gst-libav",
    "gst-plugins-base",
    "gst-plugins-good",
    "gstreamer",
    "gtksourceview",
    "gupnp-igd",
    "libadwaita",
    "libsecret",
    "libsoup",
    "pango",
    "python-cairo",
    "python-cryptography",
    "python-css-parser",
    "python-emoji",
    "python-gobject",
    "python-h2",
    "python-httpx2",
    "python-keyring",
    "python-nbxmpp",
    "python-omemo-dr",
    "python-openssl",
    "python-packaging",
    "python-pillow",
    "python-precis-i18n",
    "python-pysequoia",
    "python-qrcode",
    "python-socksio",
    "python-sqlalchemy",
    "python-truststore",
    "sqlite",
]
checkdepends = [
    "python-pytest",
    "xserver-xorg-xvfb",
    *depends,
]
pkgdesc = "XMPP client"
license = "GPL-3.0-or-later"
url = "https://gajim.org"
source = f"{url}/downloads/{pkgver[: pkgver.rfind('.')]}/gajim-{pkgver}.tar.gz"
sha256 = "b23c5d6a4c423d3e7e77dab53205438bef393721ac445b4843cd1f95a9b161e1"


def post_build(self):
    self.do("./make.py", "build", "--dist=unix")


def post_install(self):
    self.do(
        "python",
        "make.py",
        "install",
        "--dist=unix",
        f"--prefix={self.chroot_destdir}/usr",
    )
