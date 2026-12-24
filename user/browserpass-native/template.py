pkgname = "browserpass-native"
pkgver = "3.1.2"
pkgrel = 0
build_style = "go"
hostmakedepends = ["go"]
pkgdesc = "Browserpass native client app"
license = "ISC"
url = "https://github.com/browserpass/browserpass-native"
source = f"{url}/releases/download/v{pkgver}/{pkgname}-{pkgver}-src.tar.gz"
sha256 = "f48e973e2b53874e691dd671dd0726a97a2b68109577ad3803fcf8cabd28fa0d"
options = ["etcfiles"]


def post_install(self):
    targetname = "com.github.browserpass.native.json"
    # Firefox
    self.install_file(
        src="browser-files/firefox-host.json",
        dest="usr/lib/mozilla/native-messaging-hosts",
        mode=0o644,
        name=targetname,
    )
    # Chromium
    self.install_file(
        src="browser-files/chromium-host.json",
        dest="etc/chromium/native-messaging-hosts",
        mode=0o644,
        name=targetname,
    )
    self.install_file(
        src="browser-files/chromium-policy.json",
        dest="etc/chromium/policies/managed",
        mode=0o644,
        name=targetname,
    )
    # Chrome
    self.install_file(
        src="browser-files/chromium-host.json",
        dest="etc/opt/chrome/native-messaging-hosts",
        mode=0o644,
        name=targetname,
    )
    self.install_file(
        src="browser-files/chromium-policy.json",
        dest="etc/opt/chrome/policies/managed",
        mode=0o644,
        name=targetname,
    )
    self.install_license("LICENSE")
