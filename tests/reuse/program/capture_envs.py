"""Check selected isolated environments and capture exact resolved package versions."""
from hashlib import sha256
import json
import os
from pathlib import Path
import platform
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
from master import GROUPS

WORK = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve()
UV = WORK / "bootstrap/bin/uv"
ENV_FOR_GROUP = {name: ("gptr_clean" if name == "gptr" else name) for name in GROUPS}
SETTINGS = dict(os.environ, UV_CACHE_DIR=str(WORK / "cache/uv"),
                UV_PYTHON_DOWNLOADS="never", UV_SYSTEM_CERTS="true")


def run(*command):
    result = subprocess.run(command, text=True, capture_output=True, env=SETTINGS)
    if result.returncode:
        raise RuntimeError(f"Command failed {command}\n{result.stdout}\n{result.stderr}")
    return result.stdout


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = {"platform": platform.platform(), "machine": platform.machine(),
                "cpu_only": True, "python_environments": {}}
    for group, env_name in ENV_FOR_GROUP.items():
        executable = WORK / "envs" / env_name / "bin/python"
        if not executable.exists():
            raise FileNotFoundError(executable)
        run(UV, "pip", "check", "--python", executable)
        freeze = run(UV, "pip", "freeze", "--python", executable)
        packages = [line for line in freeze.splitlines() if line.strip()]
        if not packages or any("==" not in line or " @ " in line or line.startswith("-e ")
                               for line in packages):
            raise ValueError(f"Environment is not fully version-pinned in freeze output: {group}")
        lock = OUT / f"{group}.txt"
        lock.write_text("\n".join(packages) + "\n")
        manifest["python_environments"][group] = {
            "environment": str(executable.parent.parent.relative_to(WORK)),
            "python": run(executable, "-V").strip(), "dependency_check": "passed",
            "packages": len(packages), "lock": lock.name,
            "lock_sha256": sha256(lock.read_bytes()).hexdigest(),
        }
    (OUT / "environment_manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
