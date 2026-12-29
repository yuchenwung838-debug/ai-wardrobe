"""Install the virtual-fitting skill and remote gallery in the active Codex home."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
NAME = "wardrobe-gallery"
URL = "https://ai-pose-gallery.anhao.app/mcp"


def install():
    cli = shutil.which("codex.exe" if os.name == "nt" else "codex")
    if not cli:
        raise RuntimeError("Codex CLI is required. Put codex on PATH first.")
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser().resolve()
    env = dict(os.environ, CODEX_HOME=str(home))
    home.mkdir(parents=True, exist_ok=True)

    def mcp(*args):
        return subprocess.run([cli, "mcp", *args], check=True, env=env,
                              capture_output=True, encoding="utf-8", timeout=60).stdout

    def connected():
        servers = json.loads(mcp("list", "--json"))
        for server in servers:
            if server["transport"].get("url") == URL and server.get("enabled"):
                return server["name"]
        if any(s["name"] == NAME or s["transport"].get("url") == URL for s in servers):
            raise RuntimeError("Conflicting or disabled gallery configuration. No change made.")
        return None

    skill = ROOT / "ai-wardrobe/skills/virtual-fitting/SKILL.md"
    body = skill.read_bytes()
    if not body.startswith(b"---") or b"name: virtual-fitting" not in body:
        raise RuntimeError("Invalid skill source.")
    folder = home / "skills" / "virtual-fitting"
    target = folder / "SKILL.md"
    if folder.resolve() != folder or target.is_symlink():
        raise RuntimeError("Refusing to write through a link.")
    if folder.exists() and (not target.is_file() or target.read_bytes() != body):
        raise RuntimeError("Existing virtual-fitting differs. Back it up first.")
    current = connected()
    if not current:
        mcp("add", NAME, "--url", URL)
        current = connected()
        if not current:
            raise RuntimeError("Gallery registration could not be verified.")
    if not target.exists():
        folder.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as f:
            f.write(body)
    if target.read_bytes() != body:
        raise RuntimeError("Skill verification failed.")
    print("Skill verified:", target)
    print("MCP enabled:", current, URL)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Also query the public gallery")
    args = parser.parse_args()
    try:
        install()
        if args.check:
            subprocess.run([sys.executable, str(ROOT / "tools/smoke.py")], check=True)
        print("Start a new Codex chat to use virtual-fitting.")
    except (RuntimeError, ValueError, OSError, subprocess.SubprocessError) as exc:
        sys.exit(str(exc))
