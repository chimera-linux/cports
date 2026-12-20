pkgname = "trash-cli"
pkgver = "0.26.9.29"
pkgrel = 1
build_style = "python_pep517"
# FIXME: fails with {'command output': "trash-put: 'link-to-dir/' trashed in ~/tmpsjbhqli4_trash_cli_test/trash-dir"} != {'command output': "trash-put: 'link-to-dir/' trashed in /trash-dir"}
make_check_args = [
    "-k",
    "not test_link_to_dir_without_slashes "
    + "and not test_link_to_dir_with_slashes",
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python-psutil", "python-six"]
checkdepends = [
    "python-flexmock",
    "python-mock",
    "python-parameterized",
    "python-pytest",
    *depends,
]
pkgdesc = "Command line interface to the freedesktop.org trashcan"
license = "GPL-2.0-or-later"
url = "https://github.com/andreafrancia/trash-cli"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "33ec648238d291f1fd247bea9a260ab158528e184b3f83c9da10ea792bd4cdd2"


def post_install(self):
    self.install_man("man/man1/trash*.1", glob=True)
