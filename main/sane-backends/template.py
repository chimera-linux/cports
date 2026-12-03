pkgname = "sane-backends"
pkgver = "1.4.0"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--disable-locking",
    "--enable-ipv6",
    "--enable-pthread",
    "--with-usb",
    "--docdir=/usr/share/doc/sane",
    "ac_cv_func_mmap_fixed_mapped=yes",
]
make_dir = "."  # bad build system
hostmakedepends = [
    "autoconf-archive",
    "automake",
    "gettext-devel",
    "libtool",
    "pkgconf",
    "python",
]
makedepends = [
    "avahi-bootstrap",
    "curl-devel",
    "dinit-chimera",
    "libgphoto2-devel",
    "libjpeg-turbo-devel",
    "libtiff-devel",
    "libusb-devel",
    "libxml2-devel",
    "linux-headers",
    "openssl3-devel",
    "v4l-utils-devel",
]
pkgdesc = "Scanner Access Now Easy"
license = "GPL-2.0-or-later WITH custom:sane-exception"
url = "http://sane-project.org"
# weird source
source = f"https://gitlab.com/-/project/429008/uploads/843c156420e211859e974f78f64c3ea3/sane-backends-{pkgver}.tar.gz"
sha256 = "f99205c903dfe2fb8990f0c531232c9a00ec9c2c66ac7cb0ce50b4af9f407a72"
# FIXME int (fails tests)
hardening = ["!int"]
# otherwise we get conflicting providers because all the
# plugins provide a libsane.so.1 soname for whatever reason
# lto causes segfaults and usb scanner detection issues
options = ["etcfiles", "!scanshlibs", "!lto"]


def post_install(self):
    self.install_license("LICENSE")

    self.install_service(self.files_path / "saned")
    self.install_sysusers(self.files_path / "saned.conf", name="saned")

    self.install_file(
        self.files_path / "saned.xinetd", "etc/xinetd.d", name="saned.conf"
    )
    self.install_file(
        "tools/udev/libsane.rules", "usr/lib/udev/rules.d", name="49-sane.rules"
    )


@split("libs")
def _(self):
    self.renames = ["libsane"]

    return self.default_libs()


@split("devel")
def _(self):
    return self.default_devel()
