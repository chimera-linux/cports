pkgname = "python-bcrypt"
pkgver = "5.1.0"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "cargo",
    "python-build",
    "python-installer",
    "python-setuptools-rust",
]
makedepends = ["python-devel", "rust-std"]
checkdepends = ["python-pytest"]
depends = ["python"]
pkgdesc = "Bcrypt password hashing for python"
license = "Apache-2.0"
url = "https://github.com/pyca/bcrypt"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "14608746fa45c496b10e2ceddfb3310ae460669c7392a64cf99efd47878a1e5f"


def prepare(self):
    from cbuild.util import cargo

    cargo.Cargo(self, wrksrc="src/_bcrypt").vendor()


def init_build(self):
    from cbuild.util import cargo

    renv = cargo.get_environment(self)
    self.make_env.update(renv)
    # siigh
    self.make_env["CARGO_HOME"] = str(self.chroot_cwd / "src/_bcrypt/.cargo")
