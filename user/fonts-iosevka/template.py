pkgname = "fonts-iosevka"
pkgver = "34.9.2"
pkgrel = 0
pkgdesc = "Versatile programming typeface"
license = "OFL-1.1"
url = "https://typeof.net/Iosevka"
_durl = f"https://github.com/be5invis/Iosevka/releases/download/v{pkgver}"
# Filled later in the template
source = [
    f"!https://github.com/be5invis/Iosevka/raw/refs/tags/v{pkgver}/LICENSE.md>LICENSE-{pkgver}.md",
    f"{_durl}/PkgTTF-Iosevka-{pkgver}.zip",
]
sha256 = [
    "4ba53c7c1cb39279aae5f8d7d22054c485c71169920e5a36ed098b115e2e3c5d",
    "76620515a293be7f7ea389d2e95c7d88c8ff3bebeb32222a8390867f338ac37a",
    "5a11f4194706b48545d4cf65bd0a44607a052bacb6bb7320cbb4311b9051de08",
    "4f6e2cb33948eb15746a6ca5145141f032604daaea74a6abd7630c5e9ca17a12",
    "956979db5d85fffca1d2f390d36d98370c7e9df5dd3b35200d6416fd33a6ea6c",
    "bb7569f6044379f7fe58e6dc32f1157a7a8950a3fd0e5c5901cf2c7075054d93",
    "08c50327e45de0152d891dcb9ba8df15f68b513ab1bbd4e822238fa4a7a67f5c",
    "858bec2e36753bd55a68e0e43fec6b684d96c1063cc1189675f82ddf4ed555ee",
    "b31cb6f72708f8e6250bd476f9a9dba12cf6def2ed93a7ef5afb7b1407d81d70",
    "a6f142e1945ff95ab420ac17c213d5cb287899d919ff790edaadf0c0c00081c1",
    "1acbdbc418a5aaf95334f13cc17ea7985c605f7636aeafdb98b65744c3e6195b",
    "e9874b466ed7a213792bc50f622cc4828831a4debce412056e5a45daa89b0ac3",
    "8cc2fbd4df852a78b76df505873444365d22476067e65d429a9360b855db7624",
    "3e66f9de7b34deed6933cb5d5a1b5b6aa14d8382d13949c885162bbd077da340",
]
options = ["empty"]


def install(self):
    self.install_file(
        "Iosevka*.ttf",
        "usr/share/fonts/iosevka",
        glob=True,
    )
    self.install_license(
        self.sources_path / f"LICENSE-{pkgver}.md", name="LICENSE.md"
    )


def _subpkg(variant):
    subpkg = "".join(["-" + c.lower() if c.isupper() else c for c in _variant])

    @split(f"{subpkg[1:]}-ttf")
    def _(self):
        self.subdesc = variant

        return [
            f"usr/share/fonts/iosevka/Iosevka{variant}-*.ttf",
        ]


for _variant in [
    "Term",
    "Aile",
    "Etoile",
    "Slab",
    "TermSlab",
    "FixedSlab",
    "CurlySlab",
    "TermCurlySlab",
    "FixedCurlySlab",
    "Curly",
    "TermCurly",
    "FixedCurly",
]:
    source += [f"{_durl}/PkgTTF-Iosevka{_variant}-{pkgver}.zip"]
    _subpkg(_variant)


@split("ttf")
def _(self):
    self.subdesc = "TrueType"
    self.depends = [self.parent]
    self.install_if = [self.parent]

    return ["usr/share/fonts/iosevka/*.ttf"]
