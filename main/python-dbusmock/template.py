pkgname = "python-dbusmock"
pkgver = "0.39.0"
pkgrel = 1
build_style = "python_pep517"
# needs upower
make_check_args = [
    "-k",
    "not test_dbusmock_test_template and not test_readme_examples",
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
]
depends = ["python-dbus"]
checkdepends = [
    "dbus",
    "libnotify",
    "modemmanager",
    "networkmanager",
    "polkit",
    "python-gobject",
    "python-pytest",
    *depends,
]
pkgdesc = "D-Bus object mocks for python"
license = "LGPL-3.0-or-later"
url = "https://github.com/martinpitt/python-dbusmock"
source = f"{url}/releases/download/{pkgver}/python_dbusmock-{pkgver}.tar.gz"
sha256 = "ca5483c0d3dc33d0208c680f8696b47a80a6e971b19ec240cefc2c252f44e03e"
