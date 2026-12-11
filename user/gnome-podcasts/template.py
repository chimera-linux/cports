pkgname = "gnome-podcasts"
pkgver = "25.3"
pkgrel = 1
build_style = "meson"
hostmakedepends = [
    "cargo-auditable",
    "desktop-file-utils",
    "gettext",
    "meson",
    "pkgconf",
]
makedepends = [
    "dbus-devel",
    "gst-plugins-bad-devel",
    "gstreamer-devel",
    "libadwaita-devel",
    "openssl4-devel",
    "rust-std",
    "sqlite-devel",
]
pkgdesc = "GTK-based podcast aggregator"
license = "GPL-3.0-or-later"
url = "https://gitlab.gnome.org/World/podcasts"
source = f"{url}/-/archive/{pkgver}/podcasts-{pkgver}.tar.gz"
sha256 = "b2d012e31f20385bbba9919dacf5783ea20fb3e60c86dfd21fdf7d8ea640d600"
# check: broken tests due to sandboxing
options = ["!check"]


def pre_prepare(self):
    # openssl 4
    self.do(
        "cargo",
        "update",
        "--package",
        "openssl-sys",
        "--precise",
        "0.9.118",
        allow_network=True,
    )
    self.do(
        "cargo",
        "update",
        "--package",
        "openssl",
        "--precise",
        "0.10.82",
        allow_network=True,
    )


def post_patch(self):
    from cbuild.util import cargo

    cargo.Cargo(self, wrksrc=".").vendor()


def init_build(self):
    from cbuild.util import cargo

    renv = cargo.get_environment(self)
    self.make_env.update(renv)


def post_install(self):
    from cbuild.util import cargo

    self.install_bin(
        cargo.target_path(self, "podcasts-gtk", "build/podcasts-gtk/src"),
        name="gnome-podcasts",
    )
