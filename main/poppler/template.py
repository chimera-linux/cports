pkgname = "poppler"
pkgver = "26.12.0"
_test_commit = "0ef006dca68d2206387eca1d36ae06733812e387"
pkgrel = 0
build_style = "cmake"
configure_args = [
    "-DENABLE_UNSTABLE_API_ABI_HEADERS=ON",
    "-DENABLE_BOOST=ON",
    "-DENABLE_CPP=ON",
    "-DENABLE_GLIB=ON",
    "-DENABLE_GOBJECT_INTROSPECTION=ON",
    "-DENABLE_NSS3=ON",
    "-DENABLE_UTILS=ON",
    "-DENABLE_QT5=OFF",
    "-DENABLE_QT6=ON",
]
# needs noto sans with font cache
make_check_args = ["-E", "fontsubsetting-basic-test"]
hostmakedepends = [
    "cmake",
    "glib-devel",
    "gobject-introspection",
    "ninja",
    "pkgconf",
]
makedepends = [
    "boost-devel",
    "cairo-devel",
    "curl-devel",
    "glib-devel",
    "gpgmepp-devel",
    "lcms2-devel",
    "libjpeg-turbo-devel",
    "libpng-devel",
    "libtiff-devel",
    "nss-devel",
    "openjpeg-devel",
    "qt6-qtbase-devel",
]
pkgdesc = "PDF rendering library"
license = "GPL-2.0-only OR GPL-3.0-only"
url = "https://poppler.freedesktop.org"
source = [
    f"{url}/poppler-{pkgver}.tar.xz",
    f"https://gitlab.freedesktop.org/poppler/test/-/archive/{_test_commit}/test-{_test_commit}.tar.gz",
]
source_paths = [".", "testdata"]
sha256 = [
    "1c15f3b4ce790e30bc3c4d32d98efb068a4d48701820ea377d257ced083be024",
    "2e355a9de298e5ced4245258193c126e16ea5cfb0c937aeb276754e9fff249ac",
]
# check_qt6_goostring crashes
hardening = ["!int"]


def init_configure(self):
    self.configure_args.append(f"-DTESTDATADIR={self.chroot_srcdir}/testdata")


@split("cpp-libs")
def _(self):
    self.subdesc = "C++ binding"
    self.renames = ["libpoppler-cpp"]

    return ["usr/lib/libpoppler-cpp.so.*"]


@split("qt6-libs")
def _(self):
    self.subdesc = "Qt6 binding"
    self.renames = ["libpoppler-qt6", "poppler-qt"]

    return ["usr/lib/libpoppler-qt6.so.*"]


@split("glib-libs")
def _(self):
    self.subdesc = "GLib binding"
    self.renames = ["libpoppler-glib"]

    return ["usr/lib/libpoppler-glib.so.*", "usr/lib/girepository-1.0"]


@split("libs")
def _(self):
    self.depends = ["poppler-data"]
    self.renames = ["libpoppler"]

    return self.default_libs()


@split("devel")
def _(self):
    self.renames = ["libpoppler-devel", "poppler-qt-devel"]

    return self.default_devel()
