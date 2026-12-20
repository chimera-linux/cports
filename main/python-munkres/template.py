pkgname = "python-munkres"
pkgver = "3.0.0"
pkgrel = 1
build_style = "python_pep517"
make_check_args = [
    "--ignore=tests/integration/test_examples_and_benchmarks.py",  # scipy
    "--ignore=tests/test_fuzz_oracle.py",  # numpy
    "--ignore=tests/test_repo_hygiene.py",  # assumes git repo
    "--deselect=tests/test_api.py::test_solve_is_consistent_with_the_exhaustive_oracle_on_rectangles",  # numpy
    "--deselect=tests/test_properties.py::test_P1_larger_matrices_match_scipy",  # numpy
]
hostmakedepends = [
    "python-build",
    "python-installer",
    "python-setuptools",
    "python-wheel",
]
depends = ["python"]
checkdepends = ["python-hypothesis", "python-pytest"]
pkgdesc = "Algorithm for the Assignment Problem in Python"
license = "Apache-2.0"
url = "http://software.clapper.org/munkres"
source = f"$(PYPI_SITE)/m/munkres/munkres-{pkgver}.tar.gz"
sha256 = "21f8a04bc28b34bbefc35d4af824b3d70de2f3d37d655da0a1474e5c2ba341bf"
