import pathlib
import shutil

import pytest


@pytest.fixture(scope="package")
def master(master):  # pragma: no cover
    with master.started():
        yield master


@pytest.fixture(scope="package")
def minion(minion):  # pragma: no cover
    with minion.started():
        yield minion


@pytest.fixture
def salt_run_cli(master):  # pragma: no cover
    return master.salt_run_cli()


@pytest.fixture
def salt_cli(master):  # pragma: no cover
    return master.salt_cli()


@pytest.fixture
def salt_call_cli(minion):  # pragma: no cover
    return minion.salt_call_cli()


@pytest.fixture(scope="module")
def salt_ssh_cli(
    master, salt_ssh_roster_file, sshd_config_dir, known_hosts_file
):  # pylint: disable=unused-argument; pragma: no cover
    return master.salt_ssh_cli(
        timeout=180,
        roster_file=salt_ssh_roster_file,
        target_host="localhost",
        client_key=str(sshd_config_dir / "client_key"),
    )


FIXTURES_FILE_ROOT = pathlib.Path(__file__).resolve().parent.parent / "fixtures" / "file"


@pytest.fixture(scope="package")
def file_roots(tmp_path_factory):  # pragma: no cover
    """
    The ``validate-saltcheck`` fixtures, with base and prod served from
    separate roots so tests can tell the environments apart, plus a base
    top file assigning ``validate-saltcheck`` so highstate tests have
    something to run.

    The fixtures are copied next to the top file so that all roots share
    one drive. On Windows, Salt's fileserver fails with "Paths don't have
    the same drive" when file_roots of one environment span several drives.
    """
    root = tmp_path_factory.mktemp("file-roots")
    for saltenv in ("base", "prod"):
        shutil.copytree(FIXTURES_FILE_ROOT / saltenv, root / saltenv)
    (root / "base" / "top.sls").write_text("base:\n  '*':\n    - validate-saltcheck\n")
    return {
        "base": [str(root / "base")],
        "prod": [str(root / "prod")],
    }


@pytest.fixture(scope="package")
def master_config(file_roots):  # pragma: no cover
    return {"file_roots": file_roots}


@pytest.fixture(scope="package")
def minion_config(file_roots):  # pragma: no cover
    # Used by ``salt-call --local``
    return {"file_roots": file_roots}
