import subprocess
import sys

CODE_SOURCE_PATH = "flask_calendar/*.py"
TEST_SOURCE_PATH = "test"


def test_ty_compliance() -> None:
    ty_binary = subprocess.check_output("which ty", shell=True, stderr=sys.stderr).decode("ascii").replace("\n", "")

    result = subprocess.call(
        "{} check {}".format(ty_binary, " ".join([CODE_SOURCE_PATH, TEST_SOURCE_PATH])),
        shell=True,
        stdout=sys.stdout,
        stderr=sys.stderr,
    )
    assert result == 0
