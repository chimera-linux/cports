pkgname = "libvirt"
pkgver = "12.10.0"
pkgrel = 0
build_style = "meson"
configure_args = [
    "-Dattr=enabled",
    "-Dblkid=enabled",
    "-Dcapng=enabled",
    "-Dcurl=enabled",
    "-Ddriver_interface=enabled",
    "-Ddriver_network=enabled",
    "-Ddriver_nodedev=enabled",
    "-Ddriver_nwfilter=enabled",
    "-Ddriver_qemu=enabled",
    "-Ddriver_secret=enabled",
    "-Ddriver_storage=enabled",
    "-Dfirewalld=enabled",
    "-Dfirewalld_zone=enabled",
    "-Dfuse=enabled",
    "-Djson_c=enabled",
    "-Dlibiscsi=enabled",
    "-Dlibnl=enabled",
    "-Dlibssh2=enabled",
    "-Dno_git=true",
    "-Dnumactl=enabled",
    "-Dpackager=Chimera Linux",
    "-Dpciaccess=enabled",
    "-Dstorage_dir=enabled",
    "-Dstorage_disk=enabled",
    "-Dstorage_fs=enabled",
    "-Dstorage_lvm=enabled",
    "-Dstorage_mpath=enabled",
    "-Dstorage_scsi=enabled",
    "-Dstorage_zfs=enabled",
    "-Dudev=enabled",
    f"-Dpackager_version={pkgver}",
    "-Dqemu_user=_libvirt-qemu",
    "-Dqemu_group=_libvirt-qemu",
    "-Dlibvirtd=disabled",
]
hostmakedepends = [
    "gettext",
    "libxml2-progs",
    "libxslt-progs",
    "meson",
    "perl",
    "pkgconf",
    "python-docutils",
]
makedepends = [
    "acl-devel",
    "attr-devel",
    "bash-completion",
    "curl-devel",
    "dinit-chimera",
    "fuse-devel",
    "glib-devel",
    "gnutls-devel",
    "json-c-devel",
    "libcap-ng-devel",
    "libiscsi-devel",
    "libnl-devel",
    "libpcap-devel",
    "libpciaccess-devel",
    "libsasl-devel",
    "libssh-devel",
    "libssh2-devel",
    "libtirpc-devel",
    "libxml2-devel",
    "linux-headers",
    "lvm2-devel",
    "numactl-devel",
    "parted-devel",
    "polkit-devel",
    "readline-devel",
    "udev-devel",
]
checkdepends = [
    "pahole",
    "python-black",
    "python-flake8",
    "python-pytest",
]
depends = ["dinit-dbus", "dnsmasq"]
pkgdesc = "API, daemon, and management tool for virtualization"
license = "LGPL-2.1-only"
url = "https://libvirt.org"
source = f"https://download.libvirt.org/libvirt-{pkgver}.tar.xz"
sha256 = "1971a88810afa93f9b82699e6c4a948664edef5aa91b19f1ffacb98b7093c588"
options = ["etcfiles"]

if self.profile.wordsize != 32:
    depends += ["virtiofsd-meta"]


def post_install(self):
    self.uninstall("usr/lib/sysusers.d")
    self.install_tmpfiles(self.files_path / "tmpfiles.conf")
    self.install_sysusers(self.files_path / "sysusers.conf")

    for service in [
        "ch",
        "interface",
        "lock",
        "log",
        "lxc",
        "network",
        "nodedev",
        "nwfilter",
        "proxy",
        "qemu",
        "secret",
        "storage",
        "vbox",
    ]:
        self.install_service(self.files_path / f"virt{service}d")


@split("devel")
def _(self):
    return self.default_devel()


@split("firewalld")
def _(self):
    self.install_if = [self.parent, "firewalld"]
    self.depends = [self.parent, "iptables-nft"]
    self.subdesc = "firewalld zones and policies"
    return ["usr/lib/firewalld"]
