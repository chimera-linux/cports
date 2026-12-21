pkgname = "cryptsetup"
pkgver = "2.8.9"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--with-crypto_backend=openssl",
    "--enable-static-cryptsetup",
    "--disable-ssh-token",
    "--disable-asciidoc",
]
hostmakedepends = [
    "automake",
    "bash",
    "gettext-devel",
    "libtool",
    "pkgconf",
]
makedepends = [
    "json-c-devel",
    "json-c-devel-static",
    "libatomic-chimera-devel",
    "libatomic-chimera-devel-static",
    "linux-headers",
    "llvm-runtimes-devel-static",
    "lvm2-devel",
    "lvm2-devel-static",
    "musl-devel",
    "musl-devel-static",
    "openssl4-devel",
    "openssl4-devel-static",
    "popt-devel",
    "popt-devel-static",
    "udev-devel",
    "udev-devel-static",
    "util-linux-blkid-devel",
    "util-linux-blkid-devel-static",
    "util-linux-uuid-devel",
    "util-linux-uuid-devel-static",
]
checkdepends = ["procps", "xz"]
pkgdesc = "Open source Linux disk encryption setup"
license = "GPL-2.0-or-later"
url = "https://gitlab.com/cryptsetup/cryptsetup"
source = (
    f"$(KERNEL_SITE)/utils/cryptsetup/v{pkgver[:-2]}/cryptsetup-{pkgver}.tar.xz"
)
sha256 = "8667085a4f59174928948b501b4a2a68f7f1cce1cfe46170b8f40fa6534742b3"

if not self.has_lto(force=True):
    # udev static library weirdness
    makedepends += ["libcap-devel-static"]
    configure_args += ["LIBS=-lcap"]


@split("static-bin")
def _(self):
    self.subdesc = "static binaries"

    return ["usr/bin/*.static"]


@split("libs")
def _(self):
    # transitional
    self.provides = [self.with_pkgver("libcryptsetup")]

    return self.default_libs()


@split("devel")
def _(self):
    return self.default_devel()
