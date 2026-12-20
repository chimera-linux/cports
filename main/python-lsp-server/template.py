pkgname = "python-lsp-server"
pkgver = "1.15.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools_scm",
]
depends = [
    "python-docstring-to-markdown",
    "python-jedi",
    "python-lsp-jsonrpc",
    "python-pluggy",
    "python-ujson",
    "python-websockets",
]
checkdepends = [
    "python-flaky",
    "python-pytest-xdist",
    *depends,
]
pkgdesc = "Python LSP server"
license = "MIT"
url = "https://github.com/python-lsp/python-lsp-server"
source = f"$(PYPI_SITE)/p/python-lsp-server/python_lsp_server-{pkgver}.tar.gz"
sha256 = "85fa090262c3d1aef09b759d98811d6cb9ad5bbc58af15d588608ae8c1925801"


def init_check(self):
    self.make_check_args += [
        f"--numprocesses={self.make_jobs}",
        "--dist=worksteal",
        # https://github.com/python-lsp/python-lsp-server/issues/679
        "--deselect=test/test_language_server.py::test_missing_message",
        # skipping all these deps
        "--ignore=test/plugins",
        "-k",
        "not test_set_flake8_using_workspace_did_change_configuration"
        + " and not test_workspace_loads_pycodestyle_config"
        + " and not test_notebook_document__did_change"
        + " and not test_notebook_document__did_open",
    ]


def post_install(self):
    self.install_license("LICENSE")
