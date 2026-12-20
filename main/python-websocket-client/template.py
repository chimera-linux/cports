pkgname = "python-websocket-client"
pkgver = "1.10.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python", "ca-certificates"]
pkgdesc = "WebSocket client for Python3"
license = "Apache-2.0"
url = "https://github.com/websocket-client/websocket-client"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "ca21324d087f3bfd1efd29c21b25687c353c4bced514eeb9bfeef15340d105f8"
# no python-socks in repo yet
options = ["!check"]
