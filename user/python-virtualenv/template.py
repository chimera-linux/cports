pkgname = "python-virtualenv"
pkgver = "21.19.0"
pkgrel = 1
build_style = "python_pep517"
make_env = {
    "SETUPTOOLS_SCM_PRETEND_VERSION": pkgver,
}
make_check_args = [
    "--deselect",
    "tests/unit/test_util.py::test_cross_device_shared_cache_keeps_group_during_copy",
]
hostmakedepends = [
    "python-build",
    "python-hatch_vcs",
    "python-hatchling",
    "python-installer",
]
depends = [
    "python-distlib",
    "python-filelock",
    "python-platformdirs",
    "python-python_discovery",
]
checkdepends = [
    "bash",
    "python-devel",
    "python-flaky",
    "python-pip",
    "python-pytest",
    "python-pytest-env",
    "python-pytest-mock",
    "python-pytest-timeout",
    "python-pytest-xdist",
    "python-setuptools",
    "python-time-machine",
    *depends,
]
pkgdesc = "Tool for managing Python virtual environments"
license = "MIT"
url = "https://virtualenv.pypa.io/en/stable"
source = f"$(PYPI_SITE)/v/virtualenv/virtualenv-{pkgver}.tar.gz"
sha256 = "123b198e16bd4700b02c01513d1c3c4e97fb0efb19cdb76c434bb1a3585e9d05"


def post_extract(self):
    # these tests use the network
    self.rm("tests/unit/create/test_creator.py")
    self.rm("tests/unit/seed/embed/test_bootstrap_link_via_app_data.py")


def post_install(self):
    self.install_license("LICENSE")
