"""Use a disposable CODEX_HOME. No model or account credentials required."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp:
    home = Path(tmp)
    env = dict(os.environ, CODEX_HOME=tmp)
    cli = "codex.exe" if os.name == "nt" else "codex"
    def run(*args, ok=True):
        p = subprocess.run(args, cwd=root, env=env, capture_output=True, encoding="utf8")
        assert (p.returncode == 0) == ok, p.stderr
        return p.stdout

    def install(ok=True):
        run(sys.executable, "install.py", ok=ok)

    assert json.loads(run(cli,"mcp","list","--json")) == []
    install()
    cfg = home / "config.toml"
    skill = home / "skills/virtual-fitting/SKILL.md"
    assert skill.read_bytes() == (root / "ai-wardrobe/skills/virtual-fitting/SKILL.md").read_bytes()
    first = cfg.read_bytes()
    install()
    assert cfg.read_bytes() == first
    skill.write_text("user edit")
    install(ok=False)
    assert skill.read_text() == "user edit"
    print("PASS fresh, repeat, preserve local edits")
with tempfile.TemporaryDirectory() as tmp:
    env = dict(os.environ, CODEX_HOME=tmp)
    cfg = Path(tmp) / "config.toml"
    cfg.write_text('[mcp_servers.wardrobe-gallery]\nurl="https://example.org/mcp"\n')
    first = cfg.read_bytes()
    install(ok=False)
    assert cfg.read_bytes() == first
    cfg.write_text('[mcp_servers.custom]\nurl="https://ai-pose-gallery.anhao.app/mcp"\n')
    first = cfg.read_bytes()
    install()
    assert cfg.read_bytes() == first
    print("PASS conflict, reuse existing server")
