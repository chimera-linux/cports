pkgname = "mangohud"
pkgver = "0.8.4"
pkgrel = 0
build_style = "meson"
configure_args = [
    "-Dappend_libdir_mangohud=false",
    "-Ddynamic_string_tokens=false",
    "-Dmangoapp=true",
    "-Dmangohudctl=true",
    "-Duse_system_spdlog=enabled",
    "-Dwith_nvml=disabled",
    "-Dwith_xnvctrl=disabled",
]
hostmakedepends = [
    "glslang-progs",
    "meson",
    "pkgconf",
    "python-mako",
]
makedepends = [
    "dbus-devel",
    "glfw-devel",
    "libglvnd-devel",
    "libx11-devel",
    "libxkbcommon-devel",
    "libxrandr-devel",
    "spdlog-devel",
    "wayland-devel",
]
checkdepends = ["appstream"]
pkgdesc = "Vulkan and OpenGL overlay for monitoring performance"
license = "MIT"
url = "https://github.com/flightlessmango/MangoHud"
source = (
    f"{url}/releases/download/v{pkgver}/MangoHud-v{pkgver}-Source-DFSG.tar.xz"
)
sha256 = "5411681fff30082ae9fc09bf27794c3ef3cd3b5ab27783fea4e2f0e899d591a3"
# https://github.com/flightlessmango/MangoHud/pull/1513
options = ["linkundefver"]


def post_install(self):
    self.install_license("LICENSE")


@split("mangoplot")
def _(self):
    self.subdesc = "benchmark log plotter"
    self.depends = [
        "python-matplotlib",
        "python-numpy",
        "python-pyqt6",
    ]

    return ["cmd:mangoplot"]
