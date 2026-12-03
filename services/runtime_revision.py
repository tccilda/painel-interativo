"""Identifica o checkout local para o log administrativo da aplicação."""

import os
from pathlib import Path
import re
import shutil
import subprocess
from threading import Lock


_lock = Lock()
_reported = False


def checkout_revision(entrypoint: Path) -> tuple[str | None, str]:
    root = entrypoint.resolve().parent
    git = shutil.which("git")
    if git is None:
        return None, "indeterminado"

    environment = {key: value for key, value in os.environ.items() if not key.upper().startswith("GIT_")}
    command = [git, "--no-optional-locks", "-c", "core.fsmonitor=false", "-C", str(root)]

    def run(*args: str) -> str | None:
        try:
            result = subprocess.run(
                [*command, *args], env=environment, capture_output=True, text=True,
                encoding="utf-8", errors="replace", shell=False, timeout=2, check=True,
            )
        except (OSError, subprocess.SubprocessError):
            return None
        return result.stdout.strip()

    top = run("rev-parse", "--show-toplevel")
    if not top or Path(top).resolve() != root:
        return None, "indeterminado"

    sha = run("rev-parse", "--verify", "HEAD")
    if sha is None or re.fullmatch(r"[0-9a-f]{40}", sha) is None:
        return None, "indeterminado"

    status = run("status", "--porcelain=v1", "--untracked-files=no", "--ignore-submodules=untracked")
    if status is None:
        return sha, "indeterminado"
    return sha, "modificado" if status else "limpo"


def log_runtime_revision(entrypoint: Path) -> None:
    global _reported
    with _lock:
        if _reported:
            return
        sha, tracked = checkout_revision(entrypoint)
        print(f"monitor_revisao sha={sha or 'indeterminado'} rastreados={tracked}", flush=True)
        _reported = True
