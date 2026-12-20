pkgname = "systemd-sbsign"
pkgver = "263"
pkgrel = 0
build_style = "meson"
configure_args = [
    "-Dacl=disabled",
    "-Dadm-group=false",
    "-Danalyze=false",
    "-Dapparmor=disabled",
    "-Daudit=disabled",
    "-Dbacklight=false",
    "-Dbinfmt=false",
    "-Dbootloader=disabled",
    "-Dbpf-framework=disabled",
    "-Dbzip2=disabled",
    "-Dcoredump=false",
    "-Ddbus=disabled",
    "-Defi=true",
    "-Delfutils=disabled",
    "-Denvironment-d=false",
    "-Dfdisk=disabled",
    "-Dgcrypt=disabled",
    "-Dglib=disabled",
    "-Dgshadow=false",
    "-Dgnutls=disabled",
    "-Dhibernate=false",
    "-Dhostnamed=false",
    "-Didn=false",
    "-Dima=false",
    "-Dinitrd=false",
    "-Dfirstboot=false",
    "-Dkernel-install=false",
    "-Dldconfig=false",
    "-Dlibc=musl",
    "-Dlibcryptsetup=disabled",
    "-Dlibcurl=disabled",
    "-Dlibfido2=disabled",
    "-Dlibidn2=disabled",
    "-Dlocaled=false",
    "-Dlogind=false",
    "-Dlz4=disabled",
    "-Dmachined=false",
    "-Dmicrohttpd=disabled",
    "-Dnetworkd=false",
    "-Dnss-myhostname=false",
    "-Dnss-resolve=disabled",
    "-Dnss-systemd=false",
    "-Doomd=false",
    "-Dopenssl=enabled",
    "-Dp11kit=disabled",
    "-Dpam=disabled",
    "-Dpcre2=disabled",
    "-Dpolkit=disabled",
    "-Dportabled=false",
    "-Dpstore=false",
    "-Dpwquality=disabled",
    "-Drandomseed=false",
    "-Dresolve=false",
    "-Drfkill=false",
    "-Dseccomp=disabled",
    "-Dselinux=disabled",
    "-Dsmack=false",
    "-Dsysext=false",
    "-Dsysusers=false",
    "-Dtimedated=false",
    "-Dtimesyncd=false",
    "-Dtmpfiles=false",
    "-Dtpm=false",
    "-Dtpm2=disabled",
    "-Dqrencode=disabled",
    "-Dquotacheck=false",
    "-Duserdb=false",
    "-Dukify=disabled",
    "-Dutmp=false",
    "-Dvconsole=false",
    "-Dwheel-group=false",
    "-Dxdg-autostart=false",
    "-Dxkbcommon=disabled",
    "-Dxz=disabled",
    "-Dzlib=disabled",
    "-Dzstd=disabled",
    "-Dhwdb=false",
    "-Dman=enabled",
    "-Dstandalone-binaries=true",
    "-Dstatic-libudev=false",
    "-Dtests=false",
    "-Dlink-boot-shared=false",
    "-Dlink-journalctl-shared=false",
    "-Dlink-networkd-shared=false",
    "-Dlink-systemctl-shared=false",
    "-Dlink-timesyncd-shared=false",
    "-Dlink-udev-shared=false",
    "-Dsplit-bin=false",
    "-Drpmmacrosdir=no",
    "-Dpamconfdir=no",
]
hostmakedepends = [
    "bash",
    "bpftool",
    "docbook-xsl-nons",
    "gperf",
    "libxslt-progs",
    "meson",
    "perl",
    "pkgconf",
    "python-jinja2",
    "python-pefile",
    "python-pyelftools",
    "python-zstandard",
    "rsync",
]
makedepends = [
    "acl-devel",
    "cryptsetup-devel",
    "curl-devel",
    "dbus-devel",
    "elfutils-devel",
    "kmod-devel",
    "libarchive-devel",
    "libbpf-devel",
    "libcap-devel",
    "libfido2-devel",
    "libgcrypt-devel",
    "libidn2-devel",
    "libmicrohttpd-devel",
    "libpwquality-devel",
    "libseccomp-devel",
    "libucontext-devel",
    "libxkbcommon-devel",
    "linux-headers",
    "linux-pam-devel",
    "lz4-devel",
    "p11-kit-devel",
    "pcre2-devel",
    "qrencode-devel",
    "tpm2-tss-devel",
    "util-linux-blkid-devel",
    "util-linux-fdisk-devel",
    "util-linux-mount-devel",
    "xz-devel",
    "zlib-ng-compat-devel",
    "zstd-devel",
]
checkdepends = ["xz", "perl"]
pkgdesc = "Sign PE binaries for EFI Secure Boot"
license = "LGPL-2.1-or-later"
url = "https://github.com/systemd/systemd"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "0749f85aab882f95d0125077682276e4b3553af9e818ac10a8e16844f46c6851"


def init_configure(self):
    # bypass some ugly configure checks
    self.configure_args.append(f"-Dtime-epoch={self.source_date_epoch}")


def post_install(self):
    self.uninstall("usr/share/factory")

    # drop some more systemd bits
    for f in [
        "etc/systemd",
        "etc/udev",
        "usr/bin/udevadm",
        "usr/include",
        "usr/lib/libsystemd.*",
        "usr/lib/libudev.*",
        "usr/lib/pkgconfig",
        "usr/lib/udev",
        "usr/bin",
        "usr/share",
        "usr/lib/sysctl.d",
        "usr/lib/modprobe.d",
        "etc",
    ]:
        self.uninstall(f, glob=True)

    for f in (self.destdir / "usr/lib/systemd").iterdir():
        # keep efi stubs
        if f.name == "systemd-sbsign":
            continue
        self.rm(f, recursive=True, glob=True)
