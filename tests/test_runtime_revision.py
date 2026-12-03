from pathlib import Path
import shutil
import subprocess
from types import SimpleNamespace

import pytest

from services import runtime_revision as revision


def test_checkout_revision_uses_actual_head_and_tracks_changes(tmp_path, monkeypatch):
    git = shutil.which("git")
    if git is None:
        pytest.skip("Git indisponível para criar checkout de teste")

    def run(*args):
        return subprocess.check_output([git, *args], cwd=tmp_path, text=True).strip()

    run("init", "-q")
    entry = tmp_path / "streamlit_app.py"
    entry.write_text("pass\n", encoding="utf-8")
    run("add", entry.name)
    run("-c", "user.name=Teste", "-c", "user.email=teste@example.invalid", "-c", "commit.gpgSign=false",
        "commit", "-qm", "Fixture local")
    expected = run("rev-parse", "HEAD")
    monkeypatch.setenv("GIT_DIR", str(tmp_path / "outro-diretorio"))
    monkeypatch.setenv("HTTPS_PROXY", "http://127.0.0.1:1")
    monkeypatch.setenv("HTTP_PROXY", "http://127.0.0.1:1")
    assert revision.checkout_revision(entry) == (expected, "limpo")
    (tmp_path / "ignorado-pela-verificacao.txt").touch()
    assert revision.checkout_revision(entry) == (expected, "limpo")
    entry.write_text("pass\npass\n", encoding="utf-8")
    assert revision.checkout_revision(entry) == (expected, "modificado")
    assert revision.checkout_revision(tmp_path / "subdir" / entry.name) == (None, "indeterminado")


@pytest.mark.parametrize("failure", [
    FileNotFoundError("caminho privado"), subprocess.TimeoutExpired("caminho privado", 2),
    subprocess.CalledProcessError(128, "caminho privado", stderr="token privado"),
])
def test_checkout_failure_is_indeterminate(tmp_path, monkeypatch, failure):
    monkeypatch.setattr(revision.shutil, "which", lambda _: "git")

    def fail(args, **options):
        assert options["shell"] is False
        assert options["timeout"] == 2
        assert options["capture_output"] is True
        assert args[-2:] == ["rev-parse", "--show-toplevel"]
        raise failure

    monkeypatch.setattr(revision.subprocess, "run", fail)
    assert revision.checkout_revision(tmp_path / "streamlit_app.py") == (None, "indeterminado")


def test_checkout_without_git(tmp_path, monkeypatch):
    monkeypatch.setattr(revision.shutil, "which", lambda _: None)
    assert revision.checkout_revision(tmp_path / "streamlit_app.py") == (None, "indeterminado")


@pytest.mark.parametrize("sha", ["abc123", "z" * 40, "b" * 40 + "\noutro dado", "c" * 40])
def test_revision_log_only_records_validated_sha_and_tracked_state(tmp_path, monkeypatch, capsys, sha):
    monkeypatch.setattr(revision.shutil, "which", lambda _: "git")
    monkeypatch.setattr(revision, "_reported", False)
    calls = []

    def run(args, **options):
        calls.append(args)
        if args[-1] == "--show-toplevel":
            return SimpleNamespace(stdout=str(tmp_path), stderr="token privado")
        if args[-1] == "HEAD":
            return SimpleNamespace(stdout=sha, stderr="token privado")
        return SimpleNamespace(stdout=" M caminho/privado.py", stderr="token privado")

    monkeypatch.setattr(revision.subprocess, "run", run)
    entrypoint = Path(tmp_path / "streamlit_app.py")
    revision.log_runtime_revision(entrypoint)
    revision.log_runtime_revision(entrypoint)
    output = capsys.readouterr()
    valid = sha == "c" * 40
    expected = f"{sha} rastreados=modificado" if valid else "indeterminado rastreados=indeterminado"
    assert output.out == f"monitor_revisao sha={expected}\n"
    assert output.err == ""
    assert len(calls) == (3 if valid else 2)


def test_valid_head_with_unknown_tracked_status(tmp_path, monkeypatch):
    monkeypatch.setattr(revision.shutil, "which", lambda _: "git")
    sha = "a" * 40

    def run(args, **options):
        if args[-1] == "--show-toplevel":
            return SimpleNamespace(stdout=str(tmp_path))
        if args[-1] == "HEAD":
            return SimpleNamespace(stdout=sha)
        raise subprocess.CalledProcessError(128, args)

    monkeypatch.setattr(revision.subprocess, "run", run)
    assert revision.checkout_revision(tmp_path / "streamlit_app.py") == (sha, "indeterminado")
