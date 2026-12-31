pkgname = "openssh"
pkgver = "10.7_p2"
pkgrel = 0
build_style = "gnu_configure"
configure_args = [
    "--datadir=/usr/share/ssh",
    "--sysconfdir=/etc/ssh",
    "--disable-wtmp",
    "--disable-utmp",
    "--without-selinux",
    "--without-rpath",
    "--without-zlib-version-check",
    "--without-ssl-engine",
    "--with-mantype=doc",
    "--with-pam",
    "--with-libedit",
    "--with-kerberos5",
    "--with-pid-dir=/run",
    "--with-privsep-user=nobody",
    "--with-privsep-path=/var/chroot/ssh",
    "--with-xauth=/usr/bin/xauth",
    "--with-security-key-builtin",
    "--disable-strip",
    "ac_cv_header_sys_cdefs_h=false",
]
make_check_target = "tests"
make_check_args = ["-j1"]
hostmakedepends = [
    "automake",
    "pkgconf",
]
makedepends = [
    "dinit-chimera",
    "heimdal-devel",
    "ldns-devel",
    "libedit-devel",
    "libfido2-devel",
    "linux-pam-devel",
    "openssl4-devel",
    "zlib-ng-compat-devel",
]
pkgdesc = "OpenSSH free Secure Shell (SSH) client and server implementation"
license = "SSH-OpenSSH"
url = "https://www.openssh.com"
source = f"https://ftp.openbsd.org/pub/OpenBSD/OpenSSH/portable/openssh-{pkgver.replace('_', '')}.tar.gz"
sha256 = "16f91007ae0b9730bafaa2d5f2ecf085e03e815d2c4283c325b4bfbb20d12460"
file_modes = {"usr/lib/ssh-keysign": 0o4755}
# CFI: does not work; maybe make testsuite work first
hardening = ["vis", "!cfi"]
# portable openssh is not very portable
options = ["!check"]


def init_configure(self):
    self.configure_args += ["--with-ldns=" + str(self.profile.sysroot / "usr")]


def post_install(self):
    self.rename("etc/ssh", "usr/share/ssh", relative=False)

    self.install_license("LICENCE")

    self.install_file(
        self.files_path / "sshd.pam", "usr/lib/pam.d", name="sshd"
    )

    # the version from NetBSD; version in contrib/ is not portable
    # https://gitlab.com/phil_hands/ssh-copy-id/-/work_items/5
    self.install_bin(self.files_path / "ssh-copy-id")
    self.install_man(self.files_path / "ssh-copy-id.1")

    self.install_tmpfiles(self.files_path / "tmpfiles.conf")

    self.install_service(self.files_path / "ssh-keygen")
    self.install_service(self.files_path / "sshd")
    self.install_service(self.files_path / "ssh-agent.user")
