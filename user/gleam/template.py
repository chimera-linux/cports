pkgname = "gleam"
pkgver = "1.20.0"
pkgrel = 0
build_style = "cargo"
make_check_args = [
    "--",
    # overflows the stack on ppc64le
    "--skip=type_::tests::no_stack_overflow_for_nested_use",
    # checks files that would be git ingored, but the tarball is not a git repo
    "--skip=tests::all_files_have_copyright_notice",
    # tries to access network to fetch dependency
    "--skip=tests::escript_success_with_dependency",
    # tries to use network to fetch gleam_stdlib
    "--skip=tests::publish_default_main",
    # tries to access network to choose version of gleam_stdlib
    "--skip=tests::output::echo_dict",
    # tries to access network to choose version of gleam_stdlib
    "--skip=tests::gleam_run_and_test_inside_newly_created_project",
    # tries to access network to choose version of gleam_stdlib
    "--skip=tests::gleam_docs_build",
    # tries to access network to choose version of gleam_stdlib
    "--skip=tests::root_package_is_not_compiled_when_running_a_dependency_module",
    # needs deno
    "--skip=tests::test_deno_specific_configuration",
]
hostmakedepends = ["cargo-auditable"]
checkdepends = ["erlang", "git", "nodejs"]
depends = ["erlang"]
pkgdesc = "Friendly language for building scalable type-safe systems"
license = "Apache-2.0"
url = "https://gleam.run"
source = (
    f"https://github.com/gleam-lang/gleam/archive/refs/tags/v{pkgver}.tar.gz"
)
sha256 = "cf0478f158bf724638497f04bc1fe533793f67b7c799d9f39f683263b4b91a39"


def install(self):
    from cbuild.util import cargo

    self.install_bin(cargo.target_path(self, "gleam"))
