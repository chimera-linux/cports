pkgname = "kwin"
pkgver = "6.8.4"
pkgrel = 0
build_style = "cmake"
make_check_args = [
    "-E",
    "(kwin-testClientMachine"  # initTestCase() segfaults in libc.so after 5s
    + "|kwin-testActivation"  # needs compositing
    + "|kwin-testTranslucency"  # needs compositing
    + "|kwin-testPopupOpenCloseAnimation"  # needs compositing
    + "|kwin-testDontCrashCancelAnimation"  # needs compositing
    + "|kwin-testWindowSelection"  # needs compositing
    + "|kwin-testSubsurface"  # needs compositing
    + "|kwin-testOutputChanges"  # needs compositing
    + "|kwin-testTouchInput"  # needs compositing
    + "|kwin-testLayerShellV1Window"  # needs compositing
    + "|kwin-testFakeInput"  # needs compositing
    + "|kwin-testIdleInhibition"  # needs compositing
    + "|kwin-testPlasmaWindow"  # libc++abi: terminating; testLockScreenNoPlasmaWindow() 'lockStateChangedSpy.wait()' returned FALSE, plasmawindow_test.cpp(262)
    + "|kwin-test(|Mock)Drm"  # no DRM device access / testAmsDetection() segfaults
    + "|kwin-testButtonRebind"  # ppc64le fail weirdness?
    + "|kwin-testColorspaces"  # out of range on ppc64le float accuracy
    + "|kwin-testX11Window"  # flaky testStack* subtests
    + "|kwin-testWindowRules"  # flakes
    + "|kwin-testInputMethod"  # flakes
    + "|kwin-testFifo"  # always fails on 24Hz when run with other tests, works alone
    + "|kwin-testXwaylandInput"  # flaky testPointerEnterLeaveSsd() '!window->readyForPainting()' returned FALSE
    + "|kwin-testPointerInput"  # flaky segfaults of testEdgeBarrier subtests on loongarch64
    + "|kwin-testDnd"  # tabletDrag fails
    + "|kwin-testGameController"  # no uinput
    + "|kwin-testSceneOpenGL"  # no render node
    + "|kwin-testSceneOpenGLES"  # ditto
    + "|kwin-testDontCrashReinitializeCompositor"  # ditto
    + "|kwin-testDontCrashEmptyDeco"  # ditto
    + "|kwin-testDontCrashAuroraeDestroyDeco"  # ditto
    + "|kwin-testScreencasting"  # ditto
    + "|kwin-testSlidingPopups"  # ditto
    + "|kwin-testScriptedEffects"  # ditto
    + "|kwin-testToplevelOpenCloseAnimation"  # ditto
    + "|kwin-testDesktopSwitchingAnimation"  # ditto
    + "|kwin-testMinimizeAnimation"  # ditto
    + "|kwin-testMaximizeAnimation"  # ditto
    + "|^kwayland-testServerSideDecoration$"  # Tried to add event to destroyed queue
    + "|^kwayland-testDataControlInterface$"  # An issue with ext_data_control_offer_v1 metatype?
    + "|^kwin-testLockScreen$"  # broken since 296b791614 (v6.5.0)
    + "|^kwin-testStickyKeys$"  # broken since 837e084950 (v6.5.0)
    + "|^kwin-testFractionalRepaint$"  # testBottomRow() segfault in cbuild chroot, passes on host
    + "|^kwin-testXwaylandSelection$"  # primarySelectionX11ToWayland* subtests fail only on builders with 'seatPrimarySelectionChangedSpy.wait()' returned FALSE
    + "|^kwin-testSelection$"  # KWin::SelectionTest::unsetSupersededSelection() '!secondDataDeviceSelectionClearedSpy.wait(100)' returned FALSE
    + "|^kwin-testXwaylandServer.*"  # seems to need glamor
    + "|kcm_kwindecoration_smoketest"  # ???
    + ")",
    # parallel tests cause a bunch of flakes
    "-j1",
]
# D-Bus session needed by kwin-testLibinputDevice, X11 required by half the tests
make_check_wrapper = ["dbus-run-session", "xwfb-run", "--"]
hostmakedepends = [
    "cmake",
    "extra-cmake-modules",
    "gettext",
    "libcap-progs",
    "ninja",
    "pkgconf",
]
makedepends = [
    "breeze-devel",
    "kauth-devel",
    "kcmutils-devel",
    "kconfig-devel",
    "kconfigwidgets-devel",
    "kcrash-devel",
    "kdbusaddons-devel",
    "kdeclarative-devel",
    "kdecoration-devel",
    "kdoctools-devel",
    "kglobalaccel-devel",
    "kglobalacceld-devel",
    "kguiaddons-devel",
    "ki18n-devel",
    "kidletime-devel",
    "kirigami-devel",
    "knewstuff-devel",
    "knighttime-devel",
    "knotifications-devel",
    "kpackage-devel",
    "kpipewire-devel",
    "krunner-devel",
    "kscreenlocker-devel",
    "kservice-devel",
    "ksvg-devel",
    "kwayland-devel",
    "kwindowsystem-devel",
    "kxmlgui-devel",
    "lcms2-devel",
    "libcanberra-devel",
    "libcap-devel",
    "libdisplay-info-devel",
    "libei-devel",
    "libplasma-devel",
    "libqaccessibilityclient-devel",
    "libxcvt-devel",
    "milou",
    "plasma-activities-devel",
    "plasma-wayland-protocols",
    "qt6-qt5compat-devel",
    "qt6-qtbase-private-devel",  # qtguiglobal_p.h
    "qt6-qtdeclarative-devel",
    "qt6-qtsensors-devel",
    "qt6-qtsvg-devel",
    "qt6-qttools-devel",
    "qt6-qtwayland-devel",
    "wayland-protocols",
    "xcb-util-devel",
    "xwayland",
]
depends = ["aurorae", "hwdata", "milou", "qt6-qtmultimedia", "xwayland"]
checkdepends = ["breeze", "dbus", "mesa-demos-core", "xwayland-run", *depends]
pkgdesc = "KDE Wayland compositor"
license = (
    "GPL-2.0-or-later AND (GPL-2.0-only OR GPL-3.0-only) AND LGPL-2.1-only"
)
url = "https://invent.kde.org/plasma/kwin"
source = f"$(KDE_SITE)/plasma/{'.'.join(pkgver.split('.')[0:3])}/kwin-{pkgver}.tar.xz"
sha256 = "f5aab060c861f0961b747585da631d7bd781052d5096335af2afbec535daad2b"
file_modes = {
    "usr/bin/kwin_wayland": ("root", "root", 0o755),
}
file_xattrs = {
    "usr/bin/kwin_wayland": {
        "security.capability": "cap_sys_nice+ep",
    },
}
hardening = ["vis"]
# like half the tests now require render device; filtering it is futile
options = ["etcfiles", "!check"]


def post_install(self):
    self.uninstall("usr/lib/systemd/user")


@split("devel")
def _(self):
    self.depends += [self.parent]

    return self.default_devel()
