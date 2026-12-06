pkgname = "opentofu"
pkgver = "1.13.11"
pkgrel = 0
build_style = "go"
prepare_after_patch = True
make_build_args = [
    f"-ldflags=-X main.version={pkgver} -X github.com/opentofu/opentofu/version.dev=no",
    "./cmd/tofu",
]
hostmakedepends = ["go"]
checkdepends = ["bash"]
pkgdesc = "Tool for building, changing and versioning infrastructure"
license = "MPL-2.0"
url = "https://github.com/opentofu/opentofu"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "339a47d8f961b4ee4c9ff6c0b3371679419646fa8ecfebdbe4177ff994ba5bc1"
