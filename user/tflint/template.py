pkgname = "tflint"
pkgver = "0.66.0"
pkgrel = 0
build_style = "go"
hostmakedepends = ["go"]
pkgdesc = "Terraform Linter"
license = "MPL-2.0"
url = "https://github.com/terraform-linters/tflint"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "e67efd787f18bbcec641a9799f983bf1965a891fc77dc8cec5b9a24681daa7b6"
# Tests requires network connection
options = ["!check"]
