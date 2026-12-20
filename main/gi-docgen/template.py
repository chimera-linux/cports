pkgname = "gi-docgen"
pkgver = "2026.1"
pkgrel = 1
build_style = "python_pep517"
hostmakedepends = [
    "pkgconf",
    "python-build",
    "python-installer",
    "python-setuptools",
]
depends = [
    "graphviz",
    "python-jinja2",
    "python-markdown",
    "python-markupsafe",
    "python-pygments",
    "python-typogrify",
]
checkdepends = ["python-pytest", *depends]
pkgdesc = "Documentation generator for GObject-based libraries"
license = "Apache-2.0 OR GPL-3.0-or-later"
url = "https://gitlab.gnome.org/GNOME/gi-docgen"
source = f"$(GNOME_SITE)/gi-docgen/{pkgver[:-2]}/gi-docgen-{pkgver}.tar.xz"
sha256 = "c316d6c04699976b6823912aae1fb2a6a3ffa2553b422be88fb56eb881acf479"
