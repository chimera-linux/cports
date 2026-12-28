# This file provides an interface for a parsed template that is sanitized
# (unlike a raw template, which is just plain python code).
#
# It also provides a reference to what is allowed and what is not.

import fnmatch
import shutil
import time
import glob
import os
import re
import io
import ast
import importlib
import importlib.util
import pathlib
import contextlib
import builtins
import tempfile
import stat
import subprocess

from cbuild.core import logger, chroot, paths, profile, spdx, errors, git
from cbuild.util import compiler, flock
from cbuild.apk import cli, util as autil


class SkipPackage(Exception):
    pass


class StampException(BaseException):
    pass


class StampCheck:
    def __init__(self, pkg, name):
        self.pkg = pkg
        self.name = name

    def __enter__(self):
        return self

    def __exit__(self, exct, excv, tback):
        if not exct:
            (self.pkg.cwd / f".stamp_{self.name}_done").touch()
            return True

        return isinstance(excv, StampException)

    def check(self):
        if (self.pkg.cwd / f".stamp_{self.name}_done").exists():
            raise StampException()


# relocate "src" from root "root" to root "dest"
#
# e.g. _submove("foo/bar", "/a", "/b") will move "/b/foo/bar" to "/a/foo/bar"
#
def _submove(src, dest, root):
    src = pathlib.Path(src)
    dirs = src.parent
    ddirs = dest / dirs

    ddirs.mkdir(parents=True, exist_ok=True)

    fsrc = root / src
    fdest = dest / src

    if not fdest.exists():
        shutil.move(fsrc, ddirs)
    else:
        if fdest.is_dir() and fsrc.is_dir():
            # merge the directories
            for fn in fsrc.iterdir():
                _submove(fn.name, fdest, fsrc)
            # remove the source dir that should now be empty
            fsrc.rmdir()
        else:
            raise FileExistsError(f"'{fsrc}' and '{fdest}' overlap")


def _replace_fpat(inp, repldict, pattern=None):
    def repl(mobj):
        grp = mobj.group(1)
        if grp in repldict:
            return repldict[grp]
        else:
            return mobj.group(0)

    return re.sub(pattern or r"@(\w+)@", repl, inp)


tmpl_hooks = {
    "fetch",
    "extract",
    "prepare",
    "patch",
    "configure",
    "build",
    "check",
    "install",
}


def _pglob_path(oldp, patp):
    if patp.is_absolute():
        rootp = pathlib.Path("/")
        return list(rootp.glob(str(patp.relative_to(rootp))))
    return list(oldp.glob(str(patp)))


def _subst_path(pkg, pathn):
    return pathlib.Path(pathn)


class Package:
    def __init__(self):
        self.logger = logger.get()
        self.pkgname = None
        self.pkgver = None
        self.alternative = None
        self._mod_handle = None

    def log(self, msg, end="\n"):
        self.logger.out(
            "\f[cyan]" + self._get_pv() + ": \f[]\f[bold]" + msg, end
        )

    def log_red(self, msg, end="\n"):
        self.logger.out("\f[red]" + self._get_pv() + ": " + msg, end)

    def log_green(self, msg, end="\n"):
        self.logger.out("\f[green]" + self._get_pv() + ": " + msg, end)

    def log_warn(self, msg, end="\n"):
        self.logger.out(
            "\f[orange]" + self._get_pv() + ": WARNING: " + msg, end
        )

    def error(self, msg, end="\n", bt=False, hint=None):
        quiet = False
        if not msg:
            msg = ""
            quiet = True
        raise errors.PackageException(msg, end, self, bt, quiet, hint)

    def _get_pv(self):
        if self.pkgname and self.pkgver:
            return f"{self.pkgname}-{self.pkgver}-r{self.pkgrel}"
        elif self.pkgname:
            return self.pkgname
        return "cbuild"

    @property
    def full_pkgver(self):
        # if we are execing them odule, retrieve it as needed
        if self._mod_handle:
            pver = getattr(self._mod_handle, "pkgver", None)
            prel = getattr(self._mod_handle, "pkgrel", None)
            if not pver or prel is None:
                return None
        else:
            pver = self.pkgver
            prel = self.pkgrel
        # either way construct it
        return f"{pver}-r{prel}"

    @property
    def pkgname_ver(self):
        return f"{self.pkgname}={self.full_pkgver}"

    def with_pkgver(self, name):
        return f"{name}={self.full_pkgver}"

    @contextlib.contextmanager
    def pushd(self, dirn, glob=False):
        old_path = self.rparent.cwd
        old_cpath = self.rparent.chroot_cwd

        if glob:
            new_paths = _pglob_path(old_path, _subst_path(self, dirn))
            if len(new_paths) != 1:
                self.error(
                    f"path '{dirn}' must match exactly one directory", bt=True
                )
            new_path = new_paths[0]
        else:
            new_path = old_path / _subst_path(self, dirn)

        if not new_path.is_dir():
            self.error(f"path '{new_path}' is not a directory", bt=True)

        new_path = new_path.resolve()

        self.rparent.cwd = new_path
        self.rparent.chroot_cwd = pathlib.Path("/") / new_path.relative_to(
            paths.builddir()
        )

        try:
            yield
        finally:
            self.rparent.cwd = old_path
            self.rparent.chroot_cwd = old_cpath

    def cp(self, srcp, destp, recursive=False, symlinks=True, glob=False):
        srcp = _subst_path(self, srcp)
        destp = _subst_path(self, destp)

        if not glob:
            srcs = [self.rparent.cwd / srcp]
        else:
            srcs = _pglob_path(self.rparent.cwd, srcp)
            if len(srcs) < 1:
                self.error(f"path '{srcp}' does not match any files", bt=True)

        destp = self.rparent.cwd / destp

        for srcp in srcs:
            if recursive and srcp.is_dir():
                if destp.is_dir():
                    destp = destp / srcp.name
                if srcp.is_symlink():
                    ret = shutil.copy2(srcp, destp, follow_symlinks=False)
                else:
                    ret = shutil.copytree(
                        srcp, destp, symlinks=symlinks, dirs_exist_ok=True
                    )
            elif srcp.is_dir():
                self.error(
                    f"'{srcp}' is a directory, but not using 'recursive'",
                    bt=True,
                )
            else:
                ret = shutil.copy2(srcp, destp, follow_symlinks=symlinks)

        return pathlib.Path(ret)

    def mv(self, srcp, destp, glob=False):
        srcp = _subst_path(self, srcp)
        destp = self.rparent.cwd / _subst_path(self, destp)
        if not glob:
            return pathlib.Path(shutil.move(self.rparent.cwd / srcp, destp))

        srcs = _pglob_path(self.rparent.cwd, srcp)
        if len(srcs) < 1:
            self.error(f"path '{srcp}' does not match any files", bt=True)

        ret = []
        for srcp in srcs:
            ret.append(pathlib.Path(shutil.move(srcp, destp)))

        return ret

    def mkdir(self, path, parents=False):
        (self.rparent.cwd / _subst_path(self, path)).mkdir(
            parents=parents, exist_ok=parents
        )

    def _rmtree_safe(self, path):
        def _onexc(f, path, _):
            st = os.stat(path)
            if stat.S_ISLNK(st.st_mode):
                return
            newmode = st.st_mode | stat.S_IRUSR | stat.S_IWUSR
            if newmode == st.st_mode:
                return
            os.chmod(path, newmode)
            # f can be anything and we don't know the args
            if stat.S_ISDIR(st.st_mode):
                os.rmdir(path)
            else:
                os.unlink(path)

        shutil.rmtree(path, onexc=_onexc)

    def rm(self, path, recursive=False, force=False, glob=False):
        path = _subst_path(self, path)

        if not glob:
            paths = [self.rparent.cwd / path]
        else:
            paths = _pglob_path(self.rparent.cwd, path)
            if len(paths) < 1:
                self.error(f"path '{path}' does not match any files", bt=True)

        for path in paths:
            if not recursive:
                if path.is_dir() and not path.is_symlink():
                    self.error(f"'{path}' is a directory", bt=True)
                path.unlink(missing_ok=force)
            else:
                if force and not path.exists():
                    do_unl = path.is_symlink()
                    if not do_unl:
                        return
                else:
                    do_unl = not path.is_dir() or path.is_symlink()

                if do_unl:
                    path.unlink(missing_ok=force)
                else:
                    self._rmtree_safe(path)

    def ln_s(self, srcp, destp, relative=False):
        srcp = _subst_path(self, srcp)
        destp = self.rparent.cwd / _subst_path(self, destp)
        if destp.is_dir():
            destp = destp / pathlib.Path(srcp).name
        if relative:
            srcp = os.path.relpath(srcp, start=destp.parent)
        destp.symlink_to(srcp)

    def chmod(self, path, mode):
        (self.rparent.cwd / _subst_path(self, path)).chmod(mode)

    def touch_epoch(self, path):
        ts = self.rparent.source_date_epoch
        if not ts:
            return
        self.log(f"normalizing timestamp for {path}...")
        os.utime(
            self.rparent.cwd / _subst_path(self, path),
            (ts, ts),
            follow_symlinks=False,
        )

    def find(self, path, pattern, files=False):
        path = _subst_path(self, path)
        if path.is_absolute():
            for fn in path.rglob(pattern):
                if not files or fn.is_file():
                    yield fn
        else:
            cwp = self.rparent.cwd
            path = cwp / path
            for fn in path.rglob(pattern):
                if not files or fn.is_file():
                    yield fn.relative_to(cwp)


default_options = {
    #           default inherit
    "bootstrap": (False, True),
    "checkroot": (False, True),
    "installroot": (True, True),
    "keepempty": (False, False),
    "keeplibtool": (False, False),
    "brokenlinks": (False, False),
    "hardlinks": (False, False),
    "autosplit": (True, False),
    "lintcomp": (True, False),
    "lintstatic": (True, False),
    "lintpixmaps": (True, False),
    "etcfiles": (False, False),
    "distlicense": (True, False),
    "empty": (False, False),
    # actually true by default for -devel
    "splitstatic": (False, False),
    "splitudev": (True, False),
    "splitdinit": (True, False),
    "splitdoc": (True, False),
    "scantrigdeps": (True, False),
    "scanrundeps": (True, False),
    "scanshlibs": (True, False),
    "scanpkgconf": (True, False),
    "scanservices": (True, False),
    "scandevelif": (True, False),
    "scancmd": (True, False),
    "looseshlibs": (False, False),
    "textrels": (False, False),
    "execstack": (False, False),
    "foreignelf": (False, False),
    "parallel": (True, True),
    "ci": (True, True),
    "eepy": (False, True),
    "debug": (True, True),
    "strip": (True, False),
    "check": (True, True),
    "cross": (True, True),
    "lint": (True, True),
    "spdx": (True, False),
    "relr": (True, True),
    "lto": (True, True),
    "ltofull": (False, True),
    "ltostrip": (False, False),
    "linkparallel": (True, True),
    "linkundefver": (False, False),
    "linkrelax": (True, False),
    "framepointer": (True, True),
    "fullrustflags": (False, True),
    "llvmflags": (False, True),
    "sanruntime": (False, True),
}

core_fields = [
    # name default type mandatory subpkg inherit
    # core fields that are set early
    ("license", None, str, True, True, True),
    ("pkgdesc", None, str, True, True, True),
    ("pkgname", None, str, True, False, False),
    ("pkgrel", None, int, True, False, False),
    ("pkgver", None, str, True, False, False),
    ("url", None, str, True, False, False),
    # various options that can be set for the template
    ("options", [], list, False, True, False),
    # other core-ish fields
    ("broken", None, str, False, False, False),
    ("restricted", None, str, False, False, False),
    ("build_style", None, str, False, False, False),
    # sources
    ("sha256", [], (list, str), False, False, False),
    ("source", [], (list, str), False, False, False),
    ("source_headers", None, (list, dict), False, False, False),
    ("source_paths", None, list, False, False, False),
    # target support
    ("archs", None, list, False, False, False),
    # build directory and patches
    ("build_wrksrc", "", str, False, False, False),
    ("prepare_after_patch", False, bool, False, False, False),
    # dependency lists
    ("checkdepends", [], list, False, False, False),
    ("hostmakedepends", [], list, False, False, False),
    ("makedepends", [], list, False, False, False),
    ("depends", [], list, False, True, False),
    # other package lists + related
    ("provides", [], list, False, True, False),
    ("provider_priority", 0, int, False, True, True),
    ("renames", [], list, False, True, False),
    ("replaces", [], list, False, True, False),
    ("replaces_priority", 0, int, False, True, True),
    ("install_if", [], list, False, True, False),
    ("dynamic_shlibs", [], list, False, True, False),
    ("ignore_shlibs", [], list, False, True, False),
    # build systems
    ("configure_args", [], list, False, False, False),
    ("configure_script", "configure", str, False, False, False),
    ("configure_env", {}, dict, False, False, False),
    ("configure_gen", [], list, False, False, False),
    ("make_cmd", "make", str, False, False, False),
    ("make_dir", ".", str, False, False, False),
    ("make_env", {}, dict, False, False, False),
    ("make_wrapper", [], list, False, False, False),
    ("make_build_args", [], list, False, False, False),
    ("make_install_args", [], list, False, False, False),
    ("make_check_args", [], list, False, False, False),
    ("make_build_target", "", str, False, False, False),
    ("make_install_target", "install", str, False, False, False),
    ("make_check_target", "check", str, False, False, False),
    ("make_build_env", {}, dict, False, False, False),
    ("make_install_env", {}, dict, False, False, False),
    ("make_check_env", {}, dict, False, False, False),
    ("make_build_wrapper", [], list, False, False, False),
    ("make_install_wrapper", [], list, False, False, False),
    ("make_check_wrapper", [], list, False, False, False),
    # target build related
    ("protected_paths", [], list, False, True, False),
    ("nostrip_files", [], list, False, True, False),
    ("hardening", [], list, False, True, False),
    ("nopie_files", [], list, False, True, False),
    ("tools", {}, dict, False, False, False),
    ("tool_flags", {}, dict, False, False, False),
    ("env", {}, dict, False, False, False),
    ("debug_level", -1, int, False, False, False),
    # packaging
    ("subdesc", "", str, False, True, False),
    ("origin", None, str, False, True, True),
    ("triggers", [], list, False, True, False),
    ("file_modes", {}, dict, False, True, False),
    ("file_xattrs", {}, dict, False, True, False),
    ("broken_symlinks", [], list, False, True, False),
    ("skip_providers", [], list, False, True, False),
    ("skip_dependencies", [], list, False, True, False),
    ("compression", None, "comp", False, True, True),
    # wrappers
    ("exec_wrappers", [], list, False, False, False),
    # fields relating to build fields
    # cmake
    ("cmake_dir", None, str, False, False, False),
    # makefile
    ("make_use_env", False, bool, False, False, False),
    # meson
    ("meson_dir", ".", str, False, False, False),
    # golang
    ("go_mod_dl", None, str, False, False, False),
    ("go_build_tags", [], list, False, False, False),
    ("go_check_tags", [], list, False, False, False),
]

# a field priority list, the second element indicates whether
# the field should have a higher priority than its preceeding
# field (i.e. False means it has the same priority)
core_fields_priority = [
    ("pkgname", True),
    ("pkgver", True),
    ("pkgrel", True),
    ("archs", True),
    ("build_wrksrc", True),
    ("build_style", True),
    ("prepare_after_patch", True),
    ("configure_script", True),
    ("configure_args", True),
    ("configure_env", True),
    ("configure_gen", True),
    ("make_cmd", True),
    ("make_dir", True),
    ("make_env", True),
    ("make_wrapper", True),
    ("make_build_target", True),
    ("make_build_args", True),
    ("make_build_env", True),
    ("make_build_wrapper", True),
    ("make_install_target", True),
    ("make_install_args", True),
    ("make_install_env", True),
    ("make_install_wrapper", True),
    ("make_check_target", True),
    ("make_check_args", True),
    ("make_check_env", True),
    ("make_check_wrapper", True),
    ("make_use_env", True),
    ("cmake_dir", False),
    ("meson_dir", False),
    ("hostmakedepends", True),
    ("makedepends", True),
    ("checkdepends", True),
    ("depends", False),
    ("go_mod_dl", True),
    ("go_build_tags", False),
    ("go_check_tags", False),
    ("provides", True),
    ("provider_priority", True),
    ("renames", True),
    ("replaces", True),
    ("replaces_priority", True),
    ("install_if", True),
    ("dynamic_shlibs", True),
    ("ignore_shlibs", True),
    ("triggers", True),
    ("origin", True),
    ("pkgdesc", True),
    ("subdesc", True),
    ("license", True),
    ("url", True),
    ("source", True),
    ("source_headers", True),
    ("source_paths", True),
    ("sha256", True),
    ("debug_level", True),
    ("tools", True),
    ("tool_flags", True),
    ("env", True),
    ("protected_paths", True),
    ("nostrip_files", True),
    ("nopie_files", True),
    ("file_modes", True),
    ("file_xattrs", True),
    ("broken_symlinks", True),
    ("skip_dependencies", True),
    ("skip_providers", True),
    ("compression", True),
    ("hardening", True),
    ("options", True),
    ("exec_wrappers", True),
    ("restricted", True),
    ("broken", True),
]

# this will map field names to numerical indexes
core_fields_map = None

cross_tools = {
    "CC": True,
    "CXX": True,
    "CPP": True,
    "LD": True,
    "PKG_CONFIG": True,
}

sites = {
    "sourceforge": "https://downloads.sourceforge.net/sourceforge",
    "freedesktop": "https://distributions.freedesktop.org/software",
    "mozilla": "https://ftp.mozilla.org/pub",
    "debian": "https://ftp.debian.org/debian/pool",
    "ubuntu": "https://archive.ubuntu.com/ubuntu/pool",
    "nongnu": "https://download.savannah.nongnu.org/releases",
    "kernel": "https://www.kernel.org/pub/linux",
    "gnome": "https://download.gnome.org/sources",
    "xorg": "https://www.x.org/releases/individual",
    "cpan": "https://www.cpan.org/modules/by-module",
    "pypi": "https://files.pythonhosted.org/packages/source",
    "gnu": "https://ftp.gnu.org/gnu",
    "kde": "https://download.kde.org/stable",
    "kde_unstable": "https://download.kde.org/unstable",
    "xfce": "https://archive.xfce.org/src",
}


# for defaults, always make copies
def copy_of_dval(val):
    if isinstance(val, list):
        return list(val)
    if isinstance(val, dict):
        return dict(val)
    return val


def validate_type(val, tp):
    if not tp:
        return True, None
    if tp == "comp":
        if val is None:
            return True, tp
        sv = val.split(":")
        if len(sv) < 0 or len(sv) > 2:
            return False, tp
        match sv[0]:
            case "deflate" | "zstd":
                if len(sv) == 2:
                    try:
                        iv = int(sv[1])
                        if iv < 0 or iv > (9 if sv[0] == "deflate" else 22):
                            return False, tp
                    except Exception:
                        return False, tp
            case "none":
                return len(sv) == 1, tp
            case _:
                return False, tp
        return True, None
    if isinstance(tp, tuple):
        for rt in tp:
            if isinstance(val, rt):
                break
        else:
            return False, tp[0].__name__
    elif not isinstance(val, tp):
        return False, tp.__name__
    return True, None


def pkg_profile(pkg, target):
    if pkg.stage == 0 and (target == "host" or target == "target"):
        return profile.get_profile("bootstrap")
    elif target == "host":
        return profile.get_profile(chroot.host_cpu())
    elif target == "target":
        return pkg._target_profile
    elif target == "target:native":
        return pkg._target_profile._native_profile
    elif not target:
        return pkg._current_profile

    return profile.get_profile(target)


class AstValidatorVisitor(ast.NodeVisitor):
    def __init__(self, pkg):
        self.pkg = pkg
        super().__init__()

    def generic_visit(self, node):
        # skip non-assignments
        if not isinstance(node, ast.Assign):
            ast.NodeVisitor.generic_visit(self, node)
            return
        # skip not-dependencies
        lname = node.targets[0].id
        if lname not in [
            "checkdepends",
            "depends",
            "hostmakedepends",
            "makedepends",
        ]:
            ast.NodeVisitor.generic_visit(self, node)
            return
        # ensure it's a list literal
        if not isinstance(node.value, ast.List):
            self.pkg.error(f"dependency list '{lname}' is not a list literal")
        # otherwise build the entry list and ensure it's sorted
        unsorted = []
        sortcheck = True
        for e in node.value.elts:
            # horizontal lists are not sort-checked
            # however, we still verify value validity, so go over them
            if e.col_offset > 4:
                sortcheck = False
            # otherwise we always verify the contents though
            if isinstance(e, ast.Starred):
                unsorted.append(f"*{e.value.id}")
                continue
            elif isinstance(e, ast.Call):
                # calls sort before starred expressions
                # don't bother sorting by criteria as that would be fragile
                unsorted.append("#")
                continue
            elif isinstance(e, ast.Constant) and isinstance(e.value, str):
                # force literals to sort before list expansions
                unsorted.append(f"!{e.value}")
                continue
            elif isinstance(e, ast.JoinedStr):
                if len(e.values) == 0:
                    unsorted.append("!")
                elif isinstance(e.values[0], ast.Constant):
                    # consider the initial constant part of the string
                    unsorted.append(f"!{e.values[0].value}")
                else:
                    # best-effort, consider the brace
                    unsorted.append("!{")
                continue
            self.pkg.error(
                f"dependency list '{lname}' contains an invalid value",
                hint="it must be a string or a list expansion",
            )
        # and finally check
        if sortcheck:
            for i in range(len(unsorted) - 1):
                if unsorted[i] > unsorted[i + 1]:
                    self.pkg.error(f"dependency list '{lname}' is not sorted")
        # either way
        ast.NodeVisitor.generic_visit(self, node)


_tmpl_dict = {}


class Template(Package):
    def __init__(
        self,
        tmplp,
        pkgarch,
        force_mode,
        run_check,
        jobs,
        build_dbg,
        caches,
        origin,
        target=None,
        force_check=False,
        stage=3,
        bulk_mode=False,
        allow_restricted=True,
        allow_ci=True,
        data=None,
        init=True,
        contents=None,
        linter=None,
        formatter=None,
    ):
        super().__init__()

        if origin:
            self.origin_pkg = origin
        else:
            self.origin_pkg = self

        # default all the fields
        for fl, dval, tp, mand, sp, inh in core_fields:
            setattr(self, fl, copy_of_dval(dval))

        if isinstance(tmplp, str):
            tmplp = sanitize_pkgname(tmplp)

        # make this available early
        self.pkgname = tmplp.name
        self.repository = tmplp.parent.name
        self.full_pkgname = f"{self.repository}/{self.pkgname}"

        # other fields
        self.parent = None
        self.rparent = self
        self.autopkg = None
        self.used_subpackages = []
        self.all_subpackages = []
        self.subpkg_list = []
        self.source_date_epoch = None
        self.git_revision = None
        self.git_dirty = False
        self.current_sonames = {}
        self._license_install = False
        self._depends_setup = False
        self.verbose = logger.verbose()

        # assorted inputs
        self.template_path = tmplp
        self.stage = stage
        self._custom_targets = {}
        self.current_target = target
        self.force_mode = force_mode
        self.bulk_mode = bulk_mode
        self.build_dbg = build_dbg
        self.use_ccache = caches[0] if caches else None
        self.use_sccache = caches[1] if caches else None
        self.use_ltocache = caches[2] if caches else None
        self.conf_jobs = jobs[0]
        self.conf_link_threads = jobs[1]
        self._force_check = force_check
        self._allow_ci = allow_ci
        self._allow_restricted = allow_restricted
        self._data = data if data else {}
        self._linter = linter
        self._formatter = formatter

        if pkgarch:
            self._current_profile = profile.get_profile(pkgarch)
        else:
            self._current_profile = profile.get_profile("bootstrap")

        self._target_profile = self._current_profile

        self.run_check = run_check and not self._current_profile.cross

        self.exec_module(init, contents)

    def exec_module(self, init, contents=None):
        def splitpkg_deco(subname, cond=True):
            def deco(f):
                if f.__name__ != "_":
                    self.error(
                        f"subpackage function '{f.__name__}' must be called '_'"
                    )
                self.all_subpackages.append((subname, None))
                if cond:
                    self.used_subpackages.append((subname, f, None))

            return deco

        def alternative_deco(alternative, cond=True, base=None):
            def deco(f):
                if f.__name__ != "_":
                    self.error(
                        f"alternative function '{f.__name__}' must be called '_'"
                    )
                self.all_subpackages.append((base, alternative))
                if cond:
                    self.used_subpackages.append((base, f, alternative))

            return deco

        def target_deco(tname, tdep):
            def deco(f):
                if f.__name__ != "_":
                    self.error(
                        f"custom target function '{f.__name__}' must be called '_'"
                    )
                self._custom_targets[tname] = (f, tdep)

            return deco

        builtins.split = splitpkg_deco
        builtins.alternative = alternative_deco
        builtins.custom_target = target_deco
        builtins.self = self

        if contents:
            with tempfile.NamedTemporaryFile(
                "w", delete_on_close=False, suffix=".py"
            ) as nf:
                nf.write(contents)
                # make sure the contents exist...
                nf.close()
                # and build a fresh modspec
                modspec = importlib.util.spec_from_file_location(
                    self.full_pkgname, nf.name
                )
                self._mod_handle = importlib.util.module_from_spec(modspec)
                modspec.loader.exec_module(self._mod_handle)
                self._raw_mod = self._mod_handle
                self._mod_handle = None
                delattr(builtins, "alternative")
                delattr(builtins, "self")
                delattr(builtins, "split")
            if init:
                self.init_from_mod()
            return

        modh, modspec = _tmpl_dict.get(self.full_pkgname, (None, None))
        if modh:
            # found in cache, gonna need to clear the module handle
            # and then reexec it to populate it with fresh contents
            for fld in dir(modh):
                # don't mess with the internals
                if fld.startswith("__") and fld.endswith("__"):
                    continue
                delattr(modh, fld)
        else:
            # never loaded, build a fresh spec and handle
            modspec = importlib.util.spec_from_file_location(
                self.full_pkgname, self.template_path / "template.py"
            )
            modh = importlib.util.module_from_spec(modspec)
            # cache
            _tmpl_dict[self.full_pkgname] = (modh, modspec)

        self._mod_handle = modh
        modspec.loader.exec_module(modh)
        self._mod_handle = None

        delattr(builtins, "alternative")
        delattr(builtins, "self")
        delattr(builtins, "split")

        self._raw_mod = modh

        if init:
            self.init_from_mod()

    def init_from_mod(self):
        m = self._raw_mod
        prevpkg = self.pkgname

        # fill in mandatory fields
        for fl, dval, tp, mand, sp, inh in core_fields:
            # mandatory fields are all at the beginning
            if not mand:
                break
            # no validation for now, that is done later
            if hasattr(m, fl):
                setattr(self, fl, getattr(m, fl))

        # basic validation
        self.ensure_fields()

        # ensure pkgname is the same
        if self.pkgname != prevpkg:
            self.error(f"declared pkgname does not match template ({prevpkg})")

        # ensure origin is filled
        self.origin = self.pkgname

        # possibly skip very early once we have the bare minimum info
        if (
            not self.force_mode
            and not self.bulk_mode
            and not self.current_target
            and self.is_built()
        ):
            raise SkipPackage()

        # fill in core non-mandatory fields
        for fl, dval, tp, mand, sp, inh in core_fields:
            # already set
            if mand:
                continue
            # also perform type validation
            if hasattr(m, fl):
                flv = getattr(m, fl)
                vld, fl_t = validate_type(flv, tp)
                if not vld:
                    flv_t = type(flv).__name__
                    self.error(
                        f"invalid value for field {fl}",
                        hint=f"expected '{fl_t}' but got '{flv_t}'",
                    )
                # validated, set
                setattr(self, fl, flv)

        # transform options
        ropts = {}

        for dopt, dtup in default_options.items():
            ropts[dopt] = dtup[0]

        if self.pkgname.endswith("-devel"):
            ropts["splitstatic"] = True

        if self.options:
            for opt in self.options:
                neg = opt.startswith("!")
                if neg:
                    opt = opt[1:]
                if opt not in ropts:
                    self.error(f"unknown option: {opt}")
                ropts[opt] = not neg

        self.options = ropts

        self.build_style_defaults = []

        if self.build_style:
            importlib.import_module(
                f"cbuild.build_style.{self.build_style}"
            ).use(self)

        # perform initialization
        if hasattr(m, "init"):
            m.init(self)

        # set default fields for build_style if not set by template
        for fl, dval in self.build_style_defaults:
            if not hasattr(m, fl):
                setattr(self, fl, copy_of_dval(dval))

        # add our own methods
        for phase in [
            "fetch",
            "extract",
            "prepare",
            "patch",
            "configure",
            "build",
            "check",
            "install",
        ]:
            if hasattr(m, "init_" + phase):
                setattr(self, "init_" + phase, getattr(m, "init_" + phase))
            if hasattr(m, "pre_" + phase):
                setattr(self, "pre_" + phase, getattr(m, "pre_" + phase))
            if hasattr(m, phase):
                setattr(self, phase, getattr(m, phase))
            if hasattr(m, "post_" + phase):
                setattr(self, "post_" + phase, getattr(m, "post_" + phase))

        spdupes = {}
        # link subpackages and fill in their fields
        for spb, spf, spa in self.used_subpackages:
            # construct the name, spb can only be None for alternatives
            if spb:
                spn = f"{self.pkgname}-{spb}"
            else:
                spn = self.pkgname
            # construct the alternative name
            if spa:
                spn = f"{spa.removeprefix('!')}-{spn}-default"
                if spa.startswith("!"):
                    spa = None
            if spn in spdupes:
                self.error(f"subpackage '{spn}' already exists")
            if spn.lower() != spn:
                self.error(f"subpackage '{spn}' must be lowercase")
            spdupes[spn] = True
            sp = Subpackage(spn, self, alternative=spa)
            pinst = spf(sp)
            if isinstance(pinst, list):
                sp.pkg_install = _subpkg_install_list(sp, pinst)
            elif callable(pinst):
                sp.pkg_install = pinst
            else:
                self.error(
                    f"invalid return for subpackage '{spn}'",
                    hint="must return a function or a list",
                )
            # validate fields
            for fl, dval, tp, mand, asp, inh in core_fields:
                if not asp:
                    continue
                flv = getattr(sp, fl)
                vld, fl_t = validate_type(flv, tp)
                if not vld:
                    flv_t = type(flv).__name__
                    self.error(
                        f"invalid value for field {fl}",
                        hint=f"expected '{fl_t}' but got '{flv_t}'",
                    )

            # deal with options
            ropts = {}

            for dopt, dtup in default_options.items():
                if dtup[1]:
                    # global opt: inherit value
                    ropts[dopt] = self.options[dopt]
                else:
                    # per-package opt: set default
                    ropts[dopt] = dtup[0]

            if sp.pkgname.endswith("-devel"):
                ropts["splitstatic"] = True

            if sp.options:
                for opt in sp.options:
                    neg = opt.startswith("!")
                    if neg:
                        opt = opt[1:]
                    if opt not in ropts:
                        self.error(f"unknown subpackage option: {opt}")
                    ropts[opt] = not neg

            sp.options = ropts

            # go
            self.subpkg_list.append(sp)

        # sometimes things need to know if a package is buildable
        if self.broken:
            self.broken = (
                f"cannot be built, it's currently broken: {self.broken}"
            )
        elif self.restricted and not self._allow_restricted:
            self.broken = f"cannot be built, it's restricted: {self.restricted}"
        elif not self.options["ci"] and not self._allow_ci:
            self.broken = "cannot be built in CI environment"
        elif self.repository not in _allow_cats:
            self.broken = f"cannot be built, disallowed by cbuild (not in {', '.join(_allow_cats)})"
        elif self.profile.cross and not self.options["cross"]:
            self.broken = "cannot be cross-compiled"

        # if archs is present, validate it, it may mark the package broken
        self.validate_arch()

        # ensure sources and checksums are a list
        if not isinstance(self.source, list):
            self.source = [self.source]
        if self.source_headers and not isinstance(self.source_headers, list):
            self.source_headers = [self.source_headers]
        if isinstance(self.sha256, str):
            self.sha256 = [self.sha256]

        # expand source
        for i in range(len(self.source)):
            self.source[i] = _interp_url(self, self.source[i])

    def get_data(self, key, default=None):
        return self._data.get(key, default)

    def get_build_deps(self):
        from cbuild.core import dependencies

        def _resolve_bdep(opkg, depn):
            for sr in get_cats()[opkg.repository]:
                rp = paths.distdir() / sr
                tp = rp / depn / "template.py"
                if tp.is_file():
                    pn = tp.resolve().parent.name
                    return sr, pn
            return None, None

        bdeps = {}
        visited = {}
        hds, tds, rds = dependencies.setup_depends(self, True)
        for bd in (hds + tds) if not self.profile.cross else tds:
            if bd in visited:
                continue
            visited[bd] = True
            sr, pn = _resolve_bdep(self, bd)
            # just ignore unresolved stuff here, it's ok for now
            if sr:
                bdeps[f"{sr}/{pn}"] = True
        for orig, bd in rds:
            if bd in visited:
                continue
            visited[bd] = True
            sr, pn = _resolve_bdep(self, bd)
            # we need to ignore subpackages depending on their neighbors
            if sr and ((bd == orig) or (pn != self.pkgname)):
                bdeps[f"{sr}/{pn}"] = True
        # pre-sort it just in case
        return sorted(bdeps.keys())

    def dump(self):
        metadata = {}
        mlist = []
        subpkgs = []

        dumped = {
            "pkgname": self.pkgname,
            "pkgver": self.pkgver,
            "pkgrel": self.pkgrel,
            "pkgdesc": self.pkgdesc,
            "subdesc": self.subdesc,
            "license": self.license,
            "url": self.url,
            "broken": self.broken,
            "restricted": self.restricted,
            "subpackages": subpkgs,
            "variables": metadata,
        }

        for sp in self.subpkg_list:
            subpkg = {
                "pkgname": sp.pkgname,
            }
            slist = []
            for fl, dval, tp, mand, asp, inh in core_fields:
                if fl in subpkg or not asp:
                    continue
                slist.append((fl, getattr(sp, fl)))
            # append
            slist.sort(key=lambda v: v[0])
            for k, v in slist:
                subpkg[k] = v
            subpkgs.append(sp.pkgname)

        for fl, dval, tp, mand, sp, inh in core_fields:
            # skip stuff in the primary dump
            if fl in dumped:
                continue
            mlist.append((fl, getattr(self, fl)))

        mlist.sort(key=lambda v: v[0])

        for k, v in mlist:
            metadata[k] = v

        return dumped

    def setup_paths(self):
        bdirbase = paths.builddir() / "builddir"
        cbdirbase = pathlib.Path("/builddir")

        # paths that can be used by template methods
        self.files_path = self.template_path / "files"
        self.patches_path = self.template_path / "patches"
        self.sources_path = paths.sources() / f"{self.pkgname}-{self.pkgver}"
        self.bldroot_path = paths.bldroot()
        self.statedir = bdirbase / f"{self.pkgname}-{self.pkgver}"
        self.wrapperdir = self.statedir / "wrappers"

        self.destdir_base = (
            paths.builddir() / "destdir" / f"{self.pkgname}-{self.pkgver}"
        )
        if self.profile.cross:
            self.destdir_base = self.destdir_base / self.profile.arch

        self.destdir = self.destdir_base / self.pkgname

        self.srcdir = self.statedir / "wrksrc"
        self.cwd = self.srcdir / self.build_wrksrc

        if self.stage == 0:
            self.chroot_cwd = self.cwd
            self.chroot_srcdir = self.srcdir
            self.chroot_statedir = self.statedir
            self.chroot_destdir_base = self.destdir_base
            self.chroot_sources_path = self.sources_path
        else:
            self.chroot_cwd = cbdirbase / self.cwd.relative_to(bdirbase)
            self.chroot_srcdir = cbdirbase / self.srcdir.relative_to(bdirbase)
            self.chroot_statedir = cbdirbase / self.statedir.relative_to(
                bdirbase
            )
            self.chroot_destdir_base = pathlib.Path(
                f"/destdir/{self.pkgname}-{self.pkgver}"
            )
            self.chroot_sources_path = (
                pathlib.Path("/sources") / f"{self.pkgname}-{self.pkgver}"
            )
            if self.profile.cross:
                self.chroot_destdir_base = (
                    self.chroot_destdir_base / self.profile.arch
                )

        self.chroot_destdir = self.chroot_destdir_base / self.pkgname

        # now do it for all known subpackages
        for sp in self.subpkg_list:
            sp.setup_paths()

    def setup_vars(self):
        # the real job count
        if not self.options["parallel"]:
            self.make_jobs = 1
        else:
            self.make_jobs = self.conf_jobs

        if not self.options["linkparallel"]:
            self.link_threads = 1
        else:
            self.link_threads = self.conf_link_threads

        # fill the remaining toolflag lists so it's complete
        for tf in self.profile._get_supported_tool_flags():
            if tf not in self.tool_flags:
                self.tool_flags[tf] = []

        if "CC" not in self.tools:
            self.tools["CC"] = "clang"
        if "CXX" not in self.tools:
            self.tools["CXX"] = "clang++"
        if "CPP" not in self.tools:
            self.tools["CPP"] = "clang-cpp"
        if "LD" not in self.tools:
            self.tools["LD"] = "ld.lld"
        if "PKG_CONFIG" not in self.tools:
            self.tools["PKG_CONFIG"] = "pkg-config"
        if "NM" not in self.tools:
            self.tools["NM"] = "nm"
        if "AR" not in self.tools:
            self.tools["AR"] = "ar"
        if "AS" not in self.tools:
            self.tools["AS"] = "clang"
        if "RANLIB" not in self.tools:
            self.tools["RANLIB"] = "ranlib"
        if "STRIP" not in self.tools:
            self.tools["STRIP"] = "strip"
        if "OBJDUMP" not in self.tools:
            self.tools["OBJDUMP"] = "objdump"
        if "OBJCOPY" not in self.tools:
            self.tools["OBJCOPY"] = "objcopy"
        if "READELF" not in self.tools:
            self.tools["READELF"] = "readelf"

    def setup_reproducible(self):
        if self.source_date_epoch:
            return

        self.source_date_epoch = int(time.time())

        # skip for shallow clones
        shal = git.call(
            ["rev-parse", "--is-shallow-repository"], cwd=self.template_path
        )
        if shal is None:
            # not a git repository? should never happen (it's checked early)
            return

        if shal.strip() == b"true":
            # shallow clone
            return

        # also skip for treeless checkouts
        tless = git.call(
            ["config", "remote.origin.promisor"],
            cwd=self.template_path,
        )
        if tless is not None and tless.strip() == b"true":
            return

        # find whether the template dir has local modifications
        dval = git.call(["status", "-s", "--", self.template_path])
        if dval is None:
            # should not happen, but anyway...
            return

        dval = dval.strip()
        dirty = len(dval) != 0
        # early guess so we can skip calling git log
        untracked = dval.startswith(b"?")

        def _gitlog(fmt, tgt, pkg):
            bargs = ["log", "-n1", f"--format={fmt}"]
            if pkg:
                bargs += ["--", tgt]
            else:
                bargs.append(tgt)
            logv = git.call(bargs)
            if logv is None:
                return ""
            return logv.strip().decode("ascii")

        # find the last revision modifying the template
        if not untracked:
            grev = _gitlog("%H", self.template_path, True)
        else:
            grev = ""

        # 0 length means untracked in git
        if len(grev) != 40 and len(grev) != 0:
            self.error(f"invalid commit format for {self.template_path}")

        self.git_revision = grev
        self.git_dirty = dirty

        # template directory modified or not tracked, no  reproducible date
        if dirty or not grev:
            return

        # get the date of the git revision
        ts = _gitlog("%ct", grev, False)

        try:
            self.source_date_epoch = int(ts)
        except ValueError:
            self.error(f"invalid commit timestamp for {self.template_path}")

    def build_lint(self):
        if self.broken:
            self.error(self.broken)

        if self.stage == 0 and not self.options["bootstrap"]:
            self.error("attempt to bootstrap a non-bootstrap package")

        if not hasattr(self, "install"):
            self.error("template install() function is missing")

        if self.provider_priority < 0:
            self.error("provider_priority must be positive")
        if self.replaces_priority < 0:
            self.error("replaces_priority must be positive")

        # ensure subpackages have correct style and symlinks
        repo = self.repository
        bpn = self.pkgname
        for sp in self.subpkg_list:
            if sp.build_style and sp.build_style != self.build_style:
                self.error("subpackages cannot change build-style")

            tlink = f"{repo}/{sp.pkgname}"
            tpath = paths.distdir() / tlink
            if not tpath.is_symlink():
                self.error(
                    f"subpackage '{sp.pkgname}' is missing a symlink",
                    hint="run 'cbuild relink-subpkgs' to rebuild them",
                )
            if str(tpath.readlink()) != bpn:
                self.error(
                    f"subpackage '{sp.pkgname}' has incorrect symlink",
                    hint="run 'cbuild relink-subpkgs' to rebuild them",
                )

        verstr = f"{self.pkgver}-r{self.pkgrel}"

        if not autil.version_validate(verstr):
            self.error("pkgver has an invalid format")

        iifstr = f"={verstr}"

        def validate_iif(pkg):
            if len(pkg.install_if) == 0:
                return
            for iif in pkg.install_if:
                if not isinstance(iif, str) or iif.endswith(iifstr):
                    break
            else:
                self.error(
                    f"install_if for '{pkg.pkgname}' must have at least one exact '{iifstr}'"
                )

        validate_iif(self)

        for sp in self.subpkg_list:
            validate_iif(sp)

        self.validate_spdx()

        def validate_pathlist(listn):
            for p in getattr(self, listn):
                if p.startswith("/"):
                    self.error(
                        f"list '{listn}' must not contain absolute paths"
                    )

        for fld in [
            "nostrip_files",
            "nopie_files",
            "broken_symlinks",
            "skip_providers",
            "skip_dependencies",
        ]:
            validate_pathlist(fld)

        # validate other stuff
        if not self.options["lint"]:
            return

        # ensure pkgname is lowercase
        if self.pkgname.lower() != self.pkgname:
            self.error("package name must be lowercase")

        self.validate_pkgdesc()
        self.validate_url()
        self.validate_vars()

        with open(self.template_path / "template.py") as f:
            self.validate_ast(self.validate_order(f.read()))

        self.validate_extlint()
        self.validate_format()

    def resolve_depends(self):
        if self._depends_setup:
            return

        def _resolve_dep(depv):
            if isinstance(depv, str):
                return depv
            elif hasattr(depv, "pkgname_ver"):
                return depv.pkgname_ver
            else:
                self.error(f"invalid dependency value '{depv}'")

        def _resolve_obj(pkg):
            for i in range(len(pkg.depends)):
                pkg.depends[i] = _resolve_dep(pkg.depends[i])
            for i in range(len(pkg.install_if)):
                pkg.install_if[i] = _resolve_dep(pkg.install_if[i])

        _resolve_obj(self)

        for sp in self.subpkg_list:
            _resolve_obj(sp)

        self._depends_setup = True

    def ensure_fields(self):
        for fl, dval, tp, mand, sp, inh in core_fields:
            # mandatory fields are all at the beginning
            if not mand:
                break
            # basic validation of type
            flv = getattr(self, fl)
            if flv is None:
                self.error(f"mandatory template field not declared: {fl}")
            vld, fl_t = validate_type(flv, tp)
            if not vld:
                flv_t = type(flv).__name__
                self.error(
                    f"invalid value for field {fl}",
                    hint=f"expected '{fl_t}' but got '{flv_t}'",
                )

    def validate_spdx(self):
        # validate license if we need to
        if self.options["spdx"]:
            lerr = None
            try:
                self._license_install = spdx.validate(self.license)
            except RuntimeError as e:
                lerr = str(e)
            if lerr:
                self.error(f"failed validating license: {lerr}")

            for sp in self.subpkg_list:
                if sp.license == self.license:
                    continue

                lerr = None
                try:
                    sp._license_install = spdx.validate(sp.license)
                except RuntimeError as e:
                    lerr = str(e)
                if lerr:
                    self.error(f"failed validating subpackage license: {lerr}")

    def validate_url(self):
        from urllib.parse import urlparse

        succ = True

        try:
            uval = urlparse(self.url)
        except Exception:
            succ = False

        if not succ:
            self.error("failed to parse url")

        if (uval.scheme != "http") and (uval.scheme != "https"):
            self.error("url must be http or https")

        if uval.path.endswith("/"):
            self.error("url path must not end with a slash")

    def validate_pkgdesc(self):
        dstr = self.pkgdesc
        if re.search(r"\.$", dstr):
            self.error("pkgdesc should not end with a period")
        if re.search(r"^\s", dstr):
            self.error("pkgdesc should not start with whitespace")
        if re.search(r"\s$", dstr):
            self.error("pkgdesc should not end with whitespace")
        if re.search(r"^(An?|The) ", dstr):
            self.error("pkgdesc should not start with an article")
        if re.search(r"^[a-z]", dstr):
            self.error("pkgdesc should start with an uppercase letter")
        if len(dstr) > 72:
            self.error("pkgdesc should be no longer than 72 characters")
        if " written in " in dstr:
            self.error("pkgdesc should not mention the choice of language")
        if re.search(r" \(.+\)$", self.pkgdesc):
            self.error(
                "pkgdesc should not contain a (subdescription)",
                hint="use the 'subdesc' field instead",
            )

    def _get_fieldmap(self):
        global core_fields_map
        if not core_fields_map:
            core_fields_map = {}
            # initialize the priority mapping if not done already
            idx = 0
            for n, pinc in core_fields_priority:
                if pinc:
                    idx += 1
                core_fields_map[n] = idx
        return core_fields_map

    def validate_ast(self, contents):
        AstValidatorVisitor(self).visit(ast.parse(contents))

    def validate_order(self, contents):
        fmap = self._get_fieldmap()
        # by default assume success
        succ = True
        precomment = False
        midx = 0
        midx_line = None
        msg = None
        mblock = 0
        hadblank = False
        hadesc = False
        for ln in io.StringIO(contents):
            mblock += len(ln)
            if hadesc:
                hadesc = ln.endswith(("\\", "\\\n"))
                continue
            # strip trailing for the below checks
            sln = ln.rstrip()
            # stuff that ends blocks is skipped
            if sln == "]" or sln == "}" or sln == ")":
                continue
            # insides of blocks are skipped
            if sln.startswith(" "):
                if ln.endswith("\\\n"):
                    hadesc = True
                continue
            sln = sln.strip()
            # comments skip the line
            if sln.startswith("#"):
                precomment = True
                continue
            # other non-assignments terminate the lint
            ass = sln.find(" = ")
            if ass < 0 and len(sln) != 0:
                # unconsider the line
                mblock -= len(ln)
                break
            # track newlines, they can't be inside a linted block
            if len(sln) == 0:
                hadblank = True
                continue
            # self-assignment is an error
            if sln.startswith("self."):
                self.error(
                    "lint failed: change to self object at top level",
                    hint="remove the 'self.' and assign a variable",
                )
            # get the assigned name
            vnm = ln[0:ass].strip()
            # not an actual name or it starts with underscore, so skip it
            if not vnm.isidentifier() or vnm.startswith("_"):
                continue
            # had a blank and a "proper" variable was assigned
            # we do this after checking the _ prefixed ones because
            # ending the block with those is fine
            if hadblank:
                self.error(
                    "lint failed: blank line in primary block",
                    hint="remove extra separation between variable assignments",
                )
            # if options has check disabled, a reason must be given
            if vnm == "options":
                if not self.options["check"] and not precomment:
                    self.error(
                        "lint failed: check disabled but no reason given",
                        hint="put a comment above the 'options' field",
                    )
            # reset comment presence
            precomment = False
            # unknown variables must go last, so they get a fallback index
            cidx = fmap.get(vnm, len(core_fields_priority))
            if cidx < midx:
                msg = f"'{midx_line}' should go after '{vnm}'"
            elif cidx > midx:
                midx = cidx
                midx_line = vnm
                if msg:
                    succ = False
                    self.log_red(msg)
                    msg = None
        # we have reached the end, print the message if any
        if msg:
            succ = False
            self.log_red(msg)
        # if failed, error out
        if not succ:
            self.error("lint failed: incorrect variable order")
        return contents[0:mblock]

    def validate_vars(self):
        succ = True
        fmap = self._get_fieldmap()
        # validate vars
        for varn in vars(self._raw_mod):
            # custom vars should be underscored
            if varn.startswith("_"):
                continue
            # if it's a known hook/var, skip
            if callable(getattr(self._raw_mod, varn)):
                # skip if it's a function and in hooks
                if varn.startswith("pre_"):
                    cvarn = varn[4:]
                elif varn.startswith(("post_", "init_")):
                    cvarn = varn[5:]
                else:
                    cvarn = varn
                if cvarn in tmpl_hooks:
                    continue
                else:
                    self.log_red(f"unknown hook: {varn}")
                    succ = False
            else:
                # skip if it's non-function and in fields
                if varn in fmap:
                    continue
                else:
                    self.log_red(f"unknown variable: {varn}")
                    succ = False
        # error if anything failed
        if not succ:
            self.error("lint failed: invalid vars/hooks in template")

    def validate_arch(self):
        # if already broken, skip validating it
        if self.broken:
            return
        bprof = self.profile
        archn = bprof.arch
        # no archs specified: we match always
        if not self.archs:
            return
        # bad archs type
        if not isinstance(self.archs, list):
            self.broken = "archs field is malformed, cannot build"
            return
        # find matching patterns; pattern matching the arch name more exactly
        # (i.e. having more non-pattern characters) trumps the previous one
        prevmatch = None
        prevneg = False

        # function to find number of exact chars in both patterns
        def _find_exact(s):
            i = 0
            ret = 0
            while i < len(s):
                if s[i] == "*" or s[i] == "?":
                    i += 1
                    continue
                if s[i] == "[":
                    while i < len(s) and s[i] != "]":
                        i += 1
                    if i == len(s):
                        break
                    i += 1
                    continue
                ret += 1
                i += 1
            return ret

        # now match
        for v in self.archs:
            # negative match pattern: acknowledge and get the pattern
            curneg = v.startswith("!")
            if curneg:
                v = v[1:]
            # if not a match, skip
            if not fnmatch.fnmatchcase(archn, v):
                continue
            # no previous reference pattern
            if not prevmatch:
                prevmatch = v
                prevneg = curneg
                continue
            # equal patterns: skip
            if v == prevmatch:
                if prevneg != curneg:
                    self.broken = (
                        f"conflicting arch patterns: {v}, !{v}, cannot build"
                    )
                    return
                continue
            # find the non-pattern lengths
            nexactprev = _find_exact(prevmatch)
            nexactcur = _find_exact(v)
            # same number of exactly matched characters is ambiguous
            if nexactcur == nexactprev:
                if prevneg:
                    prevmatch = f"!{prevmatch}"
                if curneg:
                    v = f"!{v}"
                self.broken = (
                    f"ambiguous arch patterns: {prevmatch}, {v}, cannot build"
                )
                return
            # otherwise consider the one with longer exact match
            if nexactcur > nexactprev:
                prevmatch = v
                prevneg = curneg
        # no match or negative match
        if not prevmatch or prevneg:
            self.broken = f"this package cannot be built for {archn}"
        # otherwise we're good

    def validate_extlint(self):
        if not self._linter or self._linter == "none":
            return

        self.log("checking template validity...")

        lsplit = self._linter.split(":", 1)

        match lsplit[0]:
            case "flake8" | "ruff":
                pass
            case "auto":
                flake = shutil.which("flake8")
                if flake:
                    lsplit = ["flake8", flake]
                else:
                    ruff = shutil.which("ruff")
                    if ruff:
                        lsplit = ["ruff", ruff]
                    else:
                        self.error(
                            "could not determine template linter",
                            hint="install one or set it manually in etc/config.ini",
                        )
            case _:
                self.error(f"invalid template linter '{lsplit[0]}'")

        if len(lsplit) == 1:
            lsplit.append(lsplit[0])

        lintcmd = shutil.which(lsplit[1])
        if not lintcmd:
            self.error(f"linter '{lsplit[1]}' is not executable")

        if lsplit[0] == "flake8":
            subp = subprocess.run([lintcmd, self.template_path], check=False)
        elif lsplit[0] == "ruff":
            subp = subprocess.run(
                [lintcmd, "check", "--quiet", self.template_path], check=False
            )

        if subp.returncode != 0:
            self.error(
                "template lint failed",
                hint="read the above errors and fix them",
            )

    def validate_format(self):
        if not self._formatter or self._formatter == "none":
            return

        self.log("checking template formatting...")

        fsplit = self._formatter.split(":", 1)

        match fsplit[0]:
            case "black" | "ruff":
                pass
            case "auto":
                black = shutil.which("black")
                if black:
                    fsplit = ["black", black]
                else:
                    ruff = shutil.which("ruff")
                    if ruff:
                        fsplit = ["ruff", ruff]
                    else:
                        self.error(
                            "could not determine template formatter",
                            hint="install one or set it manually in etc/config.ini",
                        )
            case _:
                self.error(f"invalid template formatter '{fsplit[0]}'")

        if len(fsplit) == 1:
            fsplit.append(fsplit[0])

        formatcmd = shutil.which(fsplit[1])
        if not formatcmd:
            self.error(f"formatter '{fsplit[1]}' is not executable")

        if fsplit[0] == "black":
            subp = subprocess.run(
                [
                    formatcmd,
                    "--fast",
                    "--diff",
                    "--check",
                    "--quiet",
                    self.template_path,
                ],
                check=False,
            )
        elif fsplit[0] == "ruff":
            subp = subprocess.run(
                [formatcmd, "format", "--diff", "--quiet", self.template_path],
                check=False,
            )

        if subp.returncode != 0:
            self.error(
                "template is incorrectly formatted",
                hint="read the above diff and adjust accordingly",
            )

    def is_built(self, quiet=False):
        archn = self.profile.arch
        with flock.lock(flock.apklock(archn)):
            pinfo = cli.query(
                ["repositories", "version"],
                ["--from=none", self.pkgname],
                self.repository,
                arch=archn,
                allow_network=False,
                use_altrepo=False,
            )
            if not pinfo or pinfo[0]["version"] != self.full_pkgver:
                return False
            if self.origin_pkg == self and not quiet:
                self.log(f"found ({pinfo[0]['repositories'][0]})")
            return True

    def do(
        self,
        cmd,
        *args,
        env=None,
        wrksrc=None,
        capture_output=False,
        stdout=None,
        stderr=None,
        input=None,
        check=True,
        allow_network=False,
        path=None,
        tmpfiles=None,
    ):
        cpf = self.profile
        binpath = []

        cenv = {
            "CBUILD_TARGET_MACHINE": cpf.arch,
            "CBUILD_TARGET_SYSROOT": str(cpf.sysroot),
            "CBUILD_HOST_MACHINE": chroot.host_cpu(),
        }

        fakestrip = self.wrapperdir / "strip"
        if self.stage > 0:
            fakestrip = self.chroot_statedir / fakestrip.relative_to(
                self.statedir
            )

        cenv["STRIPBIN"] = str(fakestrip)

        # cflags and so on
        for k in self.tool_flags:
            cenv[k] = self.get_tool_flags(k, shell=True)

        if self.source_date_epoch:
            cenv["SOURCE_DATE_EPOCH"] = str(self.source_date_epoch)
        if cpf.triplet:
            cenv["CBUILD_TARGET_TRIPLET"] = cpf.triplet

        if self.use_ccache:
            binpath += ["/usr/lib/ccache/bin"]

        if (
            self.use_sccache
            and (self.bldroot_path / "usr/bin/sccache").exists()
        ):
            cenv["RUSTC_WRAPPER"] = "/usr/bin/sccache"
            cenv["SCCACHE_DIR"] = "/cbuild_cache/sccache"
            cenv["SCCACHE_IDLE_TIMEOUT"] = "30"

        cenv.update(self.tools)

        cenv["CC"] = self.get_tool("CC")
        cenv["CXX"] = self.get_tool("CXX")
        cenv["CPP"] = self.get_tool("CPP")
        cenv["LD"] = self.get_tool("LD")
        cenv["PKG_CONFIG"] = self.get_tool("PKG_CONFIG")

        with self.use_profile("host") as hpf:
            for k in ["CC", "CXX", "CPP", "LD", "PKG_CONFIG"]:
                cenv[f"BUILD_{k}"] = cenv[f"{k}_FOR_BUILD"] = self.get_tool(k)

            # cflags and so on
            for k in self.tool_flags:
                cenv[f"BUILD_{k}"] = cenv[f"{k}_FOR_BUILD"] = (
                    self.get_tool_flags(k, shell=True)
                )

            if hpf.triplet:
                cenv["CBUILD_HOST_TRIPLET"] = hpf.triplet

        cenv.update(self.env)
        if env:
            cenv.update(env)

        wdir = self.chroot_cwd
        if wrksrc:
            wdir = wdir / wrksrc

        fakeroot = False
        if (
            self.current_phase == "install"
            and self.options["installroot"]
            and not self.install_done
        ):
            fakeroot = True
        elif self.current_phase == "check" and self.options["checkroot"]:
            fakeroot = True

        # to avoid host fakeroot dependency
        if self.stage == 0:
            fakeroot = False

        if self.current_phase == "fetch":
            allow_network = True
        elif (
            self.current_phase != "extract"
            and self.current_phase != "patch"
            and self.current_phase != "prepare"
        ):
            allow_network = False

        lld_args = compiler._get_lld_cpuargs(self.link_threads)
        if self.options["linkundefver"]:
            lld_args += ["--undefined-version"]
        if not self.options["linkrelax"]:
            lld_args += ["--no-relax"]
        if self.use_ltocache:
            lld_args += [
                f"--thinlto-cache-policy=cache_size_bytes={self.use_ltocache}",
                "--thinlto-cache-dir=/cbuild_cache/lld_thinlto_cache",
            ]

        binpath += [str(self.chroot_statedir / "wrappers")]

        if path:
            binpath += path

        return chroot.enter(
            cmd,
            *args,
            capture_output=capture_output,
            env=cenv,
            wrkdir=wdir,
            check=check,
            bootstrapping=self.stage == 0,
            ro_root=True,
            ro_build=self.install_done,
            ro_dest=(self.current_phase != "install"),
            mount_cbuild_cache=True,
            unshare_all=not allow_network,
            fakeroot=fakeroot,
            stdout=stdout,
            stderr=stderr,
            input=input,
            lldargs=lld_args,
            binpath=binpath,
            term=True,
            tmpfiles=tmpfiles,
        )

    def stamp(self, name):
        return StampCheck(self, name)

    def get_tool_flags(
        self, name, extra_flags=None, hardening=None, shell=False, target=None
    ):
        return pkg_profile(self, target)._get_tool_flags(
            self, name, extra_flags, hardening, shell
        )

    def get_cflags(
        self, extra_flags=None, hardening=None, shell=False, target=None
    ):
        return self.get_tool_flags(
            "CFLAGS", extra_flags, hardening, shell, target
        )

    def get_cxxflags(
        self, extra_flags=None, hardening=None, shell=False, target=None
    ):
        return self.get_tool_flags(
            "CXXFLAGS", extra_flags, hardening, shell, target
        )

    def get_fflags(
        self, extra_flags=None, hardening=None, shell=False, target=None
    ):
        return self.get_tool_flags(
            "FFLAGS", extra_flags, hardening, shell, target
        )

    def get_ldflags(
        self, extra_flags=None, hardening=None, shell=False, target=None
    ):
        return self.get_tool_flags(
            "LDFLAGS", extra_flags, hardening, shell, target
        )

    def get_rustflags(
        self, extra_flags=None, hardening=None, shell=False, target=None
    ):
        return self.get_tool_flags(
            "RUSTFLAGS", extra_flags, hardening, shell, target
        )

    def get_goflags(
        self, extra_flags=None, hardening=None, shell=False, target=None
    ):
        return self.get_tool_flags(
            "GOFLAGS", extra_flags, hardening, shell, target
        )

    def get_tool(self, name, target=None):
        if name not in self.tools:
            return None

        target = pkg_profile(self, target)

        if name in cross_tools and target.cross:
            # special case for cross toolchains
            if not self.pkgname.endswith("-cross"):
                return f"{target.triplet}-{self.tools[name]}"

        return self.tools[name]

    def has_hardening(self, hname, target=None):
        target = pkg_profile(self, target)

        return profile.get_hardening(target, self)[hname]

    def has_lto(self, target=None, force=False):
        target = pkg_profile(self, target)

        return (force or self.options["lto"]) and target._has_lto(self.stage)

    def can_lto(self, target=None):
        return pkg_profile(self, target)._has_lto(self.stage)

    def get_profile(self, target=None):
        if target is None:
            return self._current_profile

        if self.stage == 0 and (target == "host" or target == "target"):
            target = "bootstrap"
        elif target == "host":
            target = chroot.host_cpu()
        elif target == "target":
            target = self._target_profile.arch
        elif target == "target:native":
            target = f"{self._target_profile.arch}:native"

        return profile.get_profile(target)

    @property
    def profile(self):
        return self.get_profile()

    @contextlib.contextmanager
    def use_profile(self, target):
        old_tgt = self.get_profile()

        try:
            self._current_profile = self.get_profile(target)
            yield self._current_profile
        finally:
            self._current_profile = old_tgt

    def uninstall(self, path, glob=False, missing_ok=False):
        if path.startswith("/"):
            raise errors.TracebackException(
                f"uninstall: path '{path}' must not be absolute"
            )
        col = path.find(":")
        if col > 0:
            sfx = path[col + 1 :]
            match path[0:col]:
                case "cmd":
                    # uninstall potential manpages and shell completions
                    # but only if they actually exist, command must exist
                    self.uninstall(f"man:{sfx}.1", glob, True)
                    self.uninstall(f"man:{sfx}.8", glob, True)
                    self.uninstall(
                        f"usr/share/bash-completion/completions/{sfx}",
                        glob,
                        True,
                    )
                    self.uninstall(
                        f"usr/share/zsh/site-functions/_{sfx}", glob, True
                    )
                    self.uninstall(
                        f"usr/share/fish/vendor_completions.d/{sfx}.fish",
                        glob,
                        True,
                    )
                    return self.uninstall(f"usr/bin/{sfx}", glob, missing_ok)
                case "lib":
                    return self.uninstall(f"usr/lib/{sfx}", glob, missing_ok)
                case "man":
                    return self.uninstall(
                        f"usr/share/man/**/man{sfx[sfx.rfind('.') + 1 :]}/{sfx}",
                        True,
                        missing_ok,
                    )
        if not glob:
            dests = [self.destdir / path]
            if not dests[0].exists() and not dests[0].is_symlink():
                if missing_ok:
                    return
                self.error(f"path '{path}' does not match anything", bt=True)
        else:
            dests = list(self.destdir.glob(path))
            if len(dests) < 1 and not missing_ok:
                self.error(f"path '{path}' does not match anything", bt=True)
        for dst in dests:
            self.rm(dst, recursive=True, force=True)

    def rename(self, src, dest, relative=True, glob=False, keep_name=False):
        if src.startswith("/"):
            raise errors.TracebackException(
                f"uninstall: path '{src}' must not be absolute"
            )
        if dest.startswith("/"):
            raise errors.TracebackException(
                f"uninstall: path '{dest}' must not be absolute"
            )
        if glob:
            tsrc = list(self.destdir.glob(src))
            if len(tsrc) != 1:
                self.error(f"rename glob '{src}' must match one result")
            src = tsrc[0]
        else:
            src = self.destdir / src
        if relative:
            dest = (src.resolve(True).parent / dest).resolve()
        else:
            dest = (self.destdir / dest).resolve()
        if keep_name:
            dest.mkdir(parents=True, exist_ok=True)
            src.rename(dest / src.name)
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            src.rename(dest)

    def install_files(self, path, dest, symlinks=True, name=None):
        path = _subst_path(self, path)
        dest = pathlib.Path(dest)
        if dest.is_absolute():
            raise errors.TracebackException(
                f"install_files: path '{dest}' must not be absolute"
            )

        path = self.cwd / path
        dfn = self.destdir / dest / (name or path.name)

        if path.is_dir():
            shutil.copytree(path, dfn, symlinks=symlinks)
        else:
            self.install_dir(dest)
            shutil.copy2(path, dfn)

    def install_dir(self, dest, mode=0o755):
        dest = pathlib.Path(dest)
        if dest.is_absolute():
            raise errors.TracebackException(
                f"install_dir: path '{dest}' must not be absolute"
            )
        dirp = self.destdir / dest
        if not dirp.is_dir():
            dirp.mkdir(parents=True)
        if mode is not None:
            dirp.chmod(mode)

    def install_file(
        self,
        src,
        dest,
        mode=0o644,
        name=None,
        glob=False,
        follow_symlinks=True,
        template=None,
        pattern=None,
    ):
        if not glob:
            srcs = [self.cwd / _subst_path(self, src)]
        else:
            if name:
                self.error("cannot specify 'name' and 'glob' together", bt=True)
            srcs = list(self.cwd.glob(src))
            if len(srcs) < 1:
                self.error(f"path '{src}' does not match any files", bt=True)
        dest = pathlib.Path(dest)
        # sanitize destination
        if dest.is_absolute():
            raise errors.TracebackException(
                f"install_file: path '{dest}' must not be absolute"
            )
        for srcv in srcs:
            # copy
            if name:
                dfn = self.destdir / dest / name
            else:
                dfn = self.destdir / dest / srcv.name
            if dfn.exists():
                raise errors.TracebackException(
                    f"install_file: destination file '{dfn}' already exists"
                )
            self.install_dir(dest)
            if template:
                with open(dfn, "w") as outf:
                    with (self.cwd / srcv).open() as inpf:
                        for ln in inpf:
                            outf.write(_replace_fpat(ln, template, pattern))
            else:
                shutil.copy2(
                    self.cwd / srcv, dfn, follow_symlinks=follow_symlinks
                )
            if mode is not None and (follow_symlinks or not dfn.is_symlink()):
                dfn.chmod(mode)

    def install_bin(self, src, mode=0o755, name=None, glob=False):
        self.install_file(src, "usr/bin", mode, name, glob)

    def install_lib(self, src, mode=0o755, name=None, glob=False):
        self.install_file(src, "usr/lib", mode, name, glob)

    def install_man(self, src, name=None, cat=None, glob=False, lang=None):
        self.install_dir("usr/share/man")
        manbase = self.destdir / "usr/share/man"
        if lang:
            manbase = manbase / lang
        if not glob:
            srcs = [self.cwd / _subst_path(self, src)]
        else:
            if name:
                self.error("cannot specify 'name' and 'glob' together", bt=True)
            srcs = list(self.cwd.glob(src))
            if len(srcs) < 1:
                self.error(f"path '{src}' does not match any files", bt=True)
        for absmn in srcs:
            origf = absmn
            comp = absmn.suffix == ".gz"
            if comp:
                absmn = absmn.with_suffix("")
                esuf = ".gz"
            else:
                esuf = ""
            mnf = absmn.name
            if not cat:
                if len(absmn.suffix) == 0:
                    raise errors.TracebackException(
                        f"install_man: manpage '{mnf}' has no section"
                    )
                try:
                    mcat = int(absmn.suffix[1:])
                except Exception:
                    raise errors.TracebackException(
                        f"install_man: manpage '{mnf}' has an invalid section"
                    )
            else:
                mcat = cat
            mandir = manbase / f"man{mcat}"
            mandir.mkdir(parents=True, exist_ok=True)
            if name:
                mnf = f"{name}.{mcat}"
            mnf = f"{mnf}{esuf}"
            shutil.copy2(origf, mandir / mnf)
            (mandir / mnf).chmod(0o644)

    def install_license(self, src, name=None, pkgname=None):
        self.install_file(
            src, "usr/share/licenses/" + (pkgname or self.pkgname), 0o644, name
        )

    def install_completion(self, src, shell, name=None):
        if not name:
            name = self.pkgname
        match shell:
            case "bash":
                self.install_file(
                    src, "usr/share/bash-completion/completions", name=name
                )
            case "zsh":
                self.install_file(
                    src, "usr/share/zsh/site-functions", name=f"_{name}"
                )
            case "fish":
                self.install_file(
                    src,
                    "usr/share/fish/vendor_completions.d",
                    name=f"{name}.fish",
                )
            case "nushell":
                self.install_file(
                    src, "usr/share/nushell/vendor/autoload", name=f"{name}.nu"
                )
            case _:
                self.error(f"unknown shell: {shell}")

    def install_service(self, src, name=None, enable=False):
        src = _subst_path(self, src)
        if src.suffix == ".user":
            svname = name or src.with_suffix("").name
            self.install_file(src, "usr/lib/dinit.d/user", name=svname)
            if enable:
                self.install_dir("usr/lib/dinit.d/user/boot.d")
                self.install_link(
                    f"usr/lib/dinit.d/user/boot.d/{svname}", f"../{svname}"
                )
        else:
            svname = name or src.name
            self.install_file(src, "usr/lib/dinit.d", name=svname)
            if enable:
                self.install_dir("usr/lib/dinit.d/boot.d")
                self.install_link(
                    f"usr/lib/dinit.d/boot.d/{svname}", f"../{svname}"
                )

    def install_tmpfiles(self, src, name=None):
        svname = name or self.pkgname
        self.install_file(src, "usr/lib/tmpfiles.d", name=f"{svname}.conf")

    def install_sysusers(self, src, name=None):
        svname = name or self.pkgname
        self.install_file(src, "usr/lib/sysusers.d", name=f"{svname}.conf")

    def install_initramfs(self, src, stype=None, name=None):
        scname = name or self.pkgname
        if stype == "hook" or not stype:
            dstp = "usr/share/initramfs-tools/hooks"
        else:
            dstp = f"usr/share/initramfs-tools/scripts/{stype}"
        self.install_file(src, dstp, mode=0o755, name=scname)

    def install_link(self, dest, tgt, absolute=False):
        dest = pathlib.Path(dest)
        if dest.is_absolute():
            raise errors.TracebackException(
                f"install_link: path '{dest}' must not be absolute"
            )
        dest = self.destdir / dest
        if not absolute and str(tgt).startswith("/"):
            raise errors.TracebackException(
                f"install_link: target '{tgt}' must not be absolute"
            )
        dest.symlink_to(tgt)

    def install_shell(self, *args):
        self.install_dir("usr/lib/shells.d")
        for s in args:
            self.install_link(
                f"usr/lib/shells.d/{os.path.basename(s)}", s, absolute=True
            )


def _default_take_extra(self, extra):
    if extra is not None:
        if isinstance(extra, list):
            for v in extra:
                self.take(v)
        else:
            extra()


def _split_static(pkg):
    for f in (pkg.parent.destdir / "usr/lib").rglob("*.a"):
        pkg.take(str(f.relative_to(pkg.parent.destdir)))


def _split_pycache(pkg):
    pyver = getattr(pkg.parent.rparent, "python_version", None)
    if not pyver:
        return

    pyver = pyver.replace(".", "")

    for f in pkg.parent.destdir.rglob("__pycache__"):
        if not f.is_dir():
            continue

        valid_pycache = set(f.glob(f"*.cpython-{pyver}.*pyc"))
        # anything that matches .pyc but doesn't match the above
        illegal_pycache = set(f.glob("*.py[co]")) - valid_pycache

        if len(illegal_pycache) > 0:
            pkg.error(f"illegal pycache: {illegal_pycache}")

        # yoink the whole dir since the contents are valid
        pkg.take(f.relative_to(pkg.parent.destdir))


def _split_dlinks(pkg):
    pkg.take("usr/lib/dinit.d/boot.d", missing_ok=True)
    pkg.take("usr/lib/dinit.d/user/boot.d", missing_ok=True)


def _split_bashcomp(pkg):
    # this is forbidden, but the linter catches it later in the bash path
    pkg.take("etc/bash_completion.d", missing_ok=True)
    pkg.take("usr/share/bash-completion", missing_ok=True)


def _split_fishcomp(pkg):
    # this is forbidden, but the linter catches it later in the fish path
    pkg.take("usr/share/fish/completions", missing_ok=True)
    pkg.take("usr/share/fish/vendor_completions.d", missing_ok=True)


def _split_locale(pkg):
    pkg.take("usr/share/locale", missing_ok=True)
    # translations for qt crap (like lxqt and assorted apps)
    pkg.take("usr/share/*/i18n/**/*.qm", missing_ok=True)
    pkg.take("usr/share/*/translations/**/*.qm", missing_ok=True)


autopkgs = [
    # dbg is handled by its own hook
    ("dbg", "debug files", None, None),
    # static is kinda special
    ("static", "static libraries", "base-devel-static", _split_static),
    ("doc", "documentation", "base-doc", lambda p: p.take_doc()),
    (
        "man",
        "manual pages",
        "base-man",
        lambda p: p.take("usr/share/man", missing_ok=True),
    ),
    # foo-dinit-links installs if foo-dinit installs
    ("dinit-links", "service links", "-dinit", _split_dlinks),
    (
        "dinit",
        "service files",
        "dinit-chimera",
        lambda p: p.take("usr/lib/dinit.d", missing_ok=True),
    ),
    (
        "initramfs-tools",
        "initramfs scripts",
        "initramfs-tools",
        lambda p: p.take("usr/share/initramfs-tools", missing_ok=True),
    ),
    (
        "udev",
        "udev rules",
        "udev-meta",
        lambda p: p.take("usr/lib/udev", missing_ok=True),
    ),
    (
        "bashcomp",
        "bash completions",
        "bash-completion",
        _split_bashcomp,
    ),
    (
        "zshcomp",
        "zsh completions",
        "zsh",
        lambda p: p.take("usr/share/zsh/site-functions", missing_ok=True),
    ),
    (
        "fishcomp",
        "fish completions",
        "fish-shell",
        _split_fishcomp,
    ),
    (
        "nucomp",
        "nu completions",
        "nushell",
        lambda p: p.take("usr/share/nushell/vendor/autoload", missing_ok=True),
    ),
    (
        "locale",
        "locale data",
        "base-locale",
        _split_locale,
    ),
    ("pycache", "Python bytecode", "python-pycache", _split_pycache),
]


class Subpackage(Package):
    def __init__(
        self,
        name,
        parent,
        oldesc=None,
        oldsdesc=None,
        alternative=None,
        auto=None,
    ):
        super().__init__()

        self.pkgname = name
        self.autopkg = auto

        self.parent = parent
        self.rparent = parent.rparent

        self.pkgver = parent.pkgver
        self.pkgrel = parent.pkgrel
        self.build_style = parent.build_style
        self.alternative = alternative

        # default subpackage fields
        for fl, dval, tp, mand, sp, inh in core_fields:
            if not sp:
                continue
            if inh:
                setattr(self, fl, copy_of_dval(getattr(parent.rparent, fl)))
            else:
                setattr(self, fl, copy_of_dval(dval))

        # set up options/replaces/renames if automatic, also setup paths
        # basically for each parent replace, we also replace matching
        # autopkg, e.g. foo replaces bar == foo-man replaces bar-man
        if auto:
            asfx = self.pkgname.removeprefix(parent.pkgname)
            self.options = parent.options
            self.skip_dependencies = parent.skip_dependencies
            self.skip_providers = parent.skip_providers
            for rep in parent.replaces:
                sn, sv, sop = autil.split_pkg_name(rep)
                if sn:
                    self.replaces.append(f"{sn}{asfx}{sop}{sv}")
            # renames are a bit simpler to deal with
            self.renames = []
            for ren in parent.renames:
                eq = ren.find("=")
                if eq < 0:
                    self.renames.append(f"{ren}{asfx}")
                else:
                    self.renames.append(f"{ren[0:eq]}{asfx}{ren[eq:]}")
            self.setup_paths()

        ddeps = []
        bdep = None
        instif = None

        if oldesc:
            self.pkgdesc = oldesc

        # default suffixes
        if name.endswith("-devel"):
            self.subdesc = "development files"
        elif name.endswith("-libs"):
            self.subdesc = "libraries"
        elif name.endswith("-progs"):
            self.subdesc = "programs"
        else:
            for apkg, adesc, iif, takef in autopkgs:
                sfx = f"-{apkg}"
                if name.endswith(sfx) and name != f"base{sfx}":
                    bdep = name.removesuffix(sfx)
                    if iif and iif.startswith("-"):
                        bdep += iif
                        instif = name
                    else:
                        instif = iif
                    # if not automatic, add the suffix
                    if auto:
                        self.subdesc = oldsdesc
                    else:
                        self.subdesc = adesc

        # by default some subpackages depend on their parent package
        if bdep:
            fbdep = f"{bdep}={parent.pkgver}-r{parent.pkgrel}"
            if not name.endswith("-man") and not name.endswith("-doc"):
                ddeps.append(fbdep)
            # they may also get automatically installed
            if instif:
                if instif == name:
                    self.install_if = [fbdep]
                else:
                    if instif == "python-pycache":
                        # this applies for auto-subpkgs at the relevant
                        # stage, as those are created using the parent
                        # very late; for any manually declared stuff
                        # this is fixed up in pre_pkg/005_py_dep
                        pyver = getattr(parent.rparent, "python_version", None)
                        if pyver:
                            instif = f"{instif}~{pyver}"
                            # we want pycaches to soft-pull the right python,
                            # in order for them to affect staging (leave no
                            # outdated pycache behind)
                            ddeps.append(f"python-python{pyver}-meta")
                    elif not instif.startswith("base-"):
                        ddeps.append(instif)
                    self.install_if = [fbdep, instif]

        self.depends = ddeps

        self.force_mode = parent.rparent.force_mode
        self.stage = parent.rparent.stage
        self._license_install = False

    def setup_paths(self):
        parent = self.parent.rparent

        self.statedir = parent.statedir
        self.destdir = parent.destdir_base / self.pkgname
        self.chroot_destdir = parent.chroot_destdir_base / self.pkgname

    def _take_impl(self, p, missing_ok, func=None):
        p = pathlib.Path(p)
        if p.is_absolute():
            self.error(f"take(): path '{p}' must not be absolute")
        origp = self.parent.destdir / p
        got = glob.glob(str(origp), recursive=True)
        if len(got) == 0 and not missing_ok:
            self.error(f"take(): path '{p}' did not match anything")
        for fullp in got:
            # relative path to the file/dir in original destdir
            pdest = self.parent.destdir
            relp = pathlib.Path(fullp).relative_to(pdest)
            self.logger.out_plain(f"  \f[green]take:\f[] {relp}")
            if func:
                func(relp)
            _submove(relp, self.destdir, pdest)

    def take(self, p, missing_ok=False):
        # handle prefix syntax
        if isinstance(p, str):
            col = p.find(":")
            if col > 0:
                sfx = p[col + 1 :]
                match p[0:col]:
                    case "cmd":
                        # take potential manpages and known shell completions
                        # only take stuff for commands that were globbed,
                        # as using the original wildcard would potentially
                        # match false positives
                        def _take_mancmd(p):
                            self._take_impl(
                                f"usr/share/man/**/man1/{p.name}.1", True
                            )
                            self._take_impl(
                                f"usr/share/man/**/man8/{p.name}.8", True
                            )
                            self._take_impl(
                                f"usr/share/bash-completion/completions/{p.name}",
                                True,
                            )
                            self._take_impl(
                                f"usr/share/zsh/site-functions/_{p.name}",
                                True,
                            )
                            self._take_impl(
                                f"usr/share/fish/vendor_completions.d/{p.name}.fish",
                                True,
                            )

                        # and then take the command itself
                        return self._take_impl(
                            f"usr/bin/{sfx}", missing_ok, _take_mancmd
                        )
                    case "lib":
                        return self._take_impl(f"usr/lib/{sfx}", missing_ok)
                    case "man":
                        dot = sfx.rfind(".")
                        return self._take_impl(
                            f"usr/share/man/**/man{sfx[dot + 1 :]}/{sfx}",
                            missing_ok,
                        )
        return self._take_impl(p, missing_ok)

    def make_link(self, path, tgt):
        dstp = self.destdir / path
        self.logger.out_plain(f"  \f[cyan]symlink:\f[] {path} -> {tgt}")
        self.mkdir(dstp.parent, parents=True)
        self.ln_s(tgt, dstp)

    def take_static(self):
        self.take("usr/lib/*.a")

    def take_devel(self, man="23"):
        for f in (self.parent.destdir / "usr/bin").glob("*-config"):
            if f.name != "pkg-config":
                self.take(f"usr/bin/{f.name}")
        self.take("usr/lib/*.a", missing_ok=True)
        # .so files are a bit special
        # we have no mechanism for bypassing errors for the special case,
        # but it's always wrong to devel actual ELF files, so the warning
        # is just in case (for linker scripts, it breaks dep tracer, but
        # can we do anything about that?)
        for f in (self.parent.destdir / "usr/lib").glob("*.so"):
            if f.is_symlink():
                self.take(f"usr/lib/{f.name}")
                continue
            # check if ELF
            with open(f, "rb") as sof:
                if sof.read(4) == b"\x7fELF":
                    self.log_warn(
                        f"{f}: unsuffixed ELF .so encountered, skipping for devel"
                    )
                    continue
            # otherwise maybe a linker script? take it
            self.log_warn(
                f"{f}: unsuffixed non-ELF .so encountered, linker script? (check dependencies)"
            )
            self.take(f"usr/lib/{f.name}")
        self.take("usr/lib/pkgconfig", missing_ok=True)
        self.take("usr/lib/cmake", missing_ok=True)
        self.take("usr/lib/glade/modules", missing_ok=True)
        self.take("usr/lib/qt6/plugins/designer", missing_ok=True)
        self.take("usr/include", missing_ok=True)
        self.take("usr/share/cmake", missing_ok=True)
        self.take("usr/share/pkgconfig", missing_ok=True)
        self.take("usr/share/aclocal", missing_ok=True)
        self.take("usr/share/gettext", missing_ok=True)
        self.take("usr/share/vala/vapi", missing_ok=True)
        self.take("usr/share/gir-[0-9]*", missing_ok=True)
        self.take("usr/share/glade/catalogs", missing_ok=True)
        if man:
            mpath = self.parent.destdir / "usr/share/man/man1"
            for f in mpath.glob("*-config.1"):
                if f.stem != "pkg-config":
                    self.take(f"usr/share/man/**/man1/{f.name}")
            self.take(f"usr/share/man/**/man[{man}]", missing_ok=True)

    def take_doc(self):
        self.take("usr/share/doc", missing_ok=True)
        self.take("usr/share/info", missing_ok=True)
        self.take("usr/share/html", missing_ok=True)
        self.take("usr/share/licenses", missing_ok=True)
        self.take("usr/share/gtk-doc", missing_ok=True)
        self.take("usr/share/ri", missing_ok=True)
        self.take("usr/share/help", missing_ok=True)
        self.take("usr/share/devhelp/books", missing_ok=True)

    def take_libs(self):
        self.take("usr/lib/lib*.so.[0-9]*")
        self.take("usr/lib/girepository-[0-9]*", missing_ok=True)

    def take_progs(self, man="18"):
        self.take("usr/bin/*")
        self.take("usr/share/bash-completion", missing_ok=True)
        self.take("usr/share/zsh", missing_ok=True)
        self.take("usr/share/fish/completions", missing_ok=True)
        self.take("usr/share/fish/vendor_completions.d", missing_ok=True)
        self.take("usr/share/nushell/vendor/autoload", missing_ok=True)
        if man:
            self.take(f"usr/share/man/**/man[{man}]", missing_ok=True)

    def default_devel(self, man="23", extra=None):
        def func():
            self.take_devel(man)
            _default_take_extra(self, extra)

        return func

    def default_static(self, extra=None):
        def func():
            self.take_static()
            _default_take_extra(self, extra)

        return func

    def default_doc(self, extra=None):
        def func():
            self.take_doc()
            _default_take_extra(self, extra)

        return func

    def default_libs(self, extra=None):
        def func():
            self.take_libs()
            _default_take_extra(self, extra)

        return func

    def default_progs(self, man="18", extra=None):
        def func():
            self.take_progs(man)
            _default_take_extra(self, extra)

        return func


def _subpkg_install_list(self, lst):
    def real_install():
        for it in lst:
            if it.startswith("?"):
                self.take(it.removeprefix("?"), missing_ok=True)
            elif it.startswith("@"):
                sd = it.removeprefix("@").split("=>")
                if len(sd) != 2 or len(sd[0]) == 0 or len(sd[1]) == 0:
                    self.error(f"malformed symlink spec '{it}'")
                self.make_link(*sd)
            else:
                self.take(it)

    return real_install


def _interp_url(pkg, url):
    if not url.startswith(("$(", "!$(")):
        return url

    import re

    def matchf(m):
        mw = m.group(1).removesuffix("_SITE").lower()
        if mw not in sites:
            pkg.error(f"malformed source URL '{url}'", bt=True)
        return sites[mw]

    return re.sub(r"\$\((\w+)\)", matchf, url)


def sanitize_pkgname(pkgname, error=True):
    # if a valid path to template.py, try translating to pkgname
    tmplp = pathlib.Path(pkgname).resolve()
    if tmplp.name == "template.py" and tmplp.is_file():
        pkgname = f"{tmplp.parent.parent.name}/{tmplp.parent.name}"
    # otherwise validate the format
    pnl = pkgname.split("/")
    if len(pnl) == 3 and pnl[2] == "":
        pnl = pnl[:-1]
    if len(pnl) != 2:
        if not error:
            return False
        raise errors.CbuildException(
            f"template name '{pkgname}' has an invalid format"
        )
    pkgname = "/".join(pnl)
    tmplpath = paths.distdir() / pkgname / "template.py"
    if not tmplpath.is_file():
        if not error:
            return None
        raise errors.CbuildException(f"missing template for '{pkgname}'")
    return tmplpath.resolve().parent


# main is always allowed and has no dependencies
_allow_cats = {"main": ["main"]}


def register_cats(cats):
    for cat in cats:
        if cat == "main":
            continue
        # full category repo name
        catrepo = f"main/chimera-repo-{cat}"
        # check if this is a valid category
        tmplpath = paths.distdir() / catrepo / "template.py"
        if not tmplpath.is_file():
            raise errors.CbuildException(
                f"missing repository template for '{cat}'"
            )
        # figure out category dependencies
        catdeps = [cat]
        tmplp = Template(
            catrepo,
            None,
            True,
            False,
            (1, 1),
            False,
            False,
            None,
            target="lint",
        )
        for d in tmplp.depends:
            cd = d.removeprefix("chimera-repo-")
            if d == cd:
                continue
            catdeps.append(cd)
        # register
        _allow_cats[cat] = catdeps


def get_cats():
    return _allow_cats
