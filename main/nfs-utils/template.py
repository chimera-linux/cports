pkgname = "nfs-utils"
pkgver = "3.2.1"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--disable-sbin-override",
    "--disable-static",
    "--enable-blkmapd",
    "--enable-junction",
    "--enable-libmount-mount",
    "--enable-nfsdcltrack",
    "--enable-svcgss",
]
make_dir = "."
hostmakedepends = [
    "automake",
    "libtool",
    "pkgconf",
    "rpcsvc-proto",
]
makedepends = [
    "dinit-chimera",
    "heimdal-devel",
    "heimdal-devel-static",
    "keyutils-devel",
    "libcap-devel",
    "libedit-readline-devel",
    "libevent-devel",
    "libnl-devel",
    "libtirpc-devel",
    "libxml2-devel",
    "linux-headers",
    "lvm2-devel",
    "musl-bsd-headers",
    "rpcbind",
    "sqlite-devel",
    "util-linux-mount-devel",
]
depends = ["python", "rpcbind"]
pkgdesc = "Utilities for managing NFS"
license = "GPL-2.0-or-later"
url = "https://linux-nfs.org"
source = f"https://cdn.kernel.org/pub/linux/utils/nfs-utils/{pkgver}/nfs-utils-{pkgver}.tar.gz"
sha256 = "e8413350e44dff59962792ad4470dfaa95c288896dc10f275593bcc04cc58234"
# FIXME
tool_flags = {
    "CFLAGS": ["-Wno-format-nonliteral", "-Wno-strict-prototypes"],
    "LDFLAGS": ["-lcom_err"],
}
file_modes = {"usr/bin/mount.nfs": ("root", "root", 0o4755)}
# tests require a running nfsd
options = ["etcfiles", "!check"]


def post_install(self):
    # helpers
    for n in ["nfs-server", "proc-fs-nfsd", "rpc_pipefs"]:
        self.install_file(self.files_path / f"dinit-{n}", "usr/lib", mode=0o755)
    # services
    for srv in [
        "blkmapd",
        "fsidd",
        "nfs-proc-nfsd",
        "nfs-rpc_pipefs",
        "nfs-server",
        "nfsdcld",
        "rpc.gssd",
        "rpc.idmapd",
        "rpc.mountd",
        "rpc.svcgssd",
        "rpc.statd",
    ]:
        self.install_service(self.files_path / srv)

    # managed by tmpfiles
    self.uninstall("var/lib/nfs")

    self.install_tmpfiles(self.files_path / "tmpfiles.conf")
    self.install_file(self.files_path / "idmapd.conf", "etc")
    self.install_file("nfs.conf", "etc")


@split("server")
def _(self):
    self.subdesc = "server components"
    self.depends = [self.parent]
    self.renames = ["nfs-server"]

    return [
        "usr/bin/nfsdcld",
        "usr/bin/rpc.mountd",
        "usr/bin/fsidd",
        "usr/bin/rpc.nfsd",
        "usr/bin/blkmapd",
        "usr/bin/nfsdclddb",
        "usr/bin/nfsdctl",
        "usr/bin/nfs-fh-verify",
        "usr/bin/nfsd-iomode-advisor",
        "usr/bin/rpc.svcgssd",
        "usr/bin/nfsdclnts",
        "usr/bin/nfsref",
        "usr/bin/nfsdcltrack",
        "usr/bin/exportfs",
        "usr/lib/dinit.d/fsidd",
        "usr/lib/dinit.d/blkmapd",
        "usr/lib/dinit.d/nfs-server",
        "usr/lib/dinit.d/nfsdcld",
        "usr/lib/dinit.d/rpc.mountd",
        "usr/lib/dinit.d/rpc.svcgssd",
        "usr/lib/dinit-nfs-server",
        "usr/lib/dinit-proc-fs-nfsd",
        "usr/share/man/man5/exports.5",
        "usr/share/man/man8/nfsdcld.8",
        "usr/share/man/man8/*mountd.8",
        "usr/share/man/man8/*nfsd.8",
        "usr/share/man/man8/blkmapd.8",
        "usr/share/man/man8/nfs-fh-verify.8",
        "usr/share/man/man8/nfsd-iomode-advisor.8",
        "usr/share/man/man8/nfsdclddb.8",
        "usr/share/man/man8/nfsdctl.8",
        "usr/share/man/man8/*svcgssd.8",
        "usr/share/man/man8/nfsdclnts.8",
        "usr/share/man/man8/nfsref.8",
        "usr/share/man/man8/nfsdcltrack.8",
        "usr/share/man/man8/exportfs.8",
    ]


@split("devel")
def _(self):
    return self.default_devel()


@split("libs")
def _(self):
    return ["usr/lib/libnfsidmap.so.*", "usr/lib/libnfsidmap"]
