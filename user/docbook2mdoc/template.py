pkgname = "docbook2mdoc"
pkgver = "1.1.0"
pkgrel = 0
build_style = "makefile"
hostmakedepends = ["musl-bsd-headers", "libbsd-devel"]
makedepends = []
pkgdesc = "DocBook to mdoc converter"
license = "ISC"
url = "https://mandoc.bsd.lv/docbook2mdoc"
source = (
    f"https://mandoc.bsd.lv/docbook2mdoc/snapshots/docbook2mdoc-{pkgver}.tgz"
)
sha256 = "9fc6411cf041ff10e76f19a50a142075a8df9d343f248e20d8fc98bf8e547c71"
# Taken from libbsd-overlay.pc
tool_flags = {
    "CFLAGS": [
        "-isystem",
        "/usr/include/bsd",
        "-DLIBBSD_OVERLAY",
    ],
    "LDFLAGS": ["-L/usr/lib", "-lbsd"],
}
# Upstream does not provide checks
options = ["!check", "!distlicense"]
