pkgname = "shim-fedora"
_shimver = "16.1"
_fedorarel = "7"
pkgver = f"{_shimver}.{_fedorarel}"
pkgrel = 0
archs = ["x86_64", "aarch64"]
pkgdesc = "UEFI shim loader"
subdesc = "signed by Microsoft for Fedora"
license = "BSD-2-Clause"
url = "https://github.com/rhboot/shim"
nostrip_files = ["usr/lib/shim-fedora/*.efi"]

match self.profile.arch:
    case "x86_64":
        source = f"https://kojipkgs.fedoraproject.org/packages/shim/{_shimver}/{_fedorarel}/x86_64/shim-x64-{_shimver}-{_fedorarel}.x86_64.rpm"
        sha256 = (
            "0a119f3488e5da27ca55c1864ee8e131afa5ecf27689385ba09b805eb00dd608"
        )
    case "aarch64":
        source = f"https://kojipkgs.fedoraproject.org//packages/shim/{_shimver}/{_fedorarel}/aarch64/shim-aa64-{_shimver}-{_fedorarel}.aarch64.rpm"
        sha256 = (
            "33597d27076e2dd42ef12c782538666f2993803b60b2a9761950f2129a6ed1d5"
        )


def install(self):
    arch = "x64" if self.profile.arch == "x86_64" else "aa64"

    self.install_dir("usr/lib/shim-fedora")
    for f in [f"mm{arch}.efi", f"shim{arch}.efi"]:
        self.install_files(
            f"usr/lib/efi/shim/16.1-7/EFI/fedora/{f}", "usr/lib/shim-fedora"
        )

    self.install_file(
        f"usr/lib/efi/shim/16.1-7/EFI/BOOT/fb{arch}.efi", "usr/lib/shim-fedora"
    )

    self.install_file(self.files_path / "BOOT.CSV", "usr/lib/shim-fedora")

    self.install_license(self.files_path / "COPYRIGHT")
